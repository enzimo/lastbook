"""Meaning-based search (retrieval.Index.semantic): per-document filtering. Small made-up index, no real library, no model.
And the index's journal where the library's folder cannot hold WAL (retrieval.Index._journaled). Never packaged."""
import importlib.util, io, os, shutil, sqlite3, sys, tempfile, unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT), str(Path(__file__).resolve().parent)]
import fixture  # noqa: E402
os.environ.setdefault('LASTBOOK_DATA', str(fixture.ensure()))
os.environ.setdefault('SURVIVAL_MODEL_BASE', 'http://127.0.0.1:9')
os.environ.setdefault('SURVIVAL_DISABLE_INDEX_WATCH', '1')
HAVE_NUMPY = importlib.util.find_spec('numpy') is not None
if HAVE_NUMPY:  # installed but broken still fails here
    import numpy as np
import retrieval  # noqa: E402

TEXT = 'Boil water for one full minute before drinking it, then let it cool and store it in a clean covered container.'


def setUpModule():
    if not HAVE_NUMPY:
        raise unittest.SkipTest('needs NumPy')


def vec(*xs):
    v = np.zeros(retrieval.DIM, dtype=np.float32)
    v[:len(xs)] = xs
    return v


class FakeEmb:
    def embed(self, texts):
        return np.array([vec(1.0)] * len(texts))


def make_index(tmp, rows):
    """rows: [(doc_id, vector)]. Writes the chunk table and vectors, returns an Index with a fake embedder."""
    tmp = Path(tmp)
    with mock.patch.object(retrieval, 'IDX', tmp), mock.patch.object(retrieval, 'AVAILABLE', True), mock.patch.object(retrieval, 'Embedder', FakeEmb):
        idx = retrieval.Index(lambda: {}, lambda r: ('', 1), tmp / 'fts.sqlite')
        db = idx._db()
        for i, (d, v) in enumerate(rows, 1):
            db.execute('INSERT INTO chunk(id,doc_id,page,t,text,active) VALUES(?,?,?,?,?,1)', (i, d, 1, float(i), TEXT))
        db.close()
        np.array([v for _, v in rows], dtype=np.float16).tofile(idx.vec_path)
        idx.emb = FakeEmb()
        idx._load(truncate=False)
    return idx


def close_index(idx):
    """Close the read-only SQLite reader that _load() keeps per thread. Windows cannot delete the temp folder while it is open."""
    c = getattr(idx._tls, 'ro', None)
    if c is not None:
        c.close()
        idx._tls.ro = None


class Semantic(unittest.TestCase):
    def test_per_document_filter_applies_before_the_cut(self):
        rows = [('a', vec(1.0))] * 50 + [('b', vec(0.8, 0.6))]  # b scores 0.8: above the floor, far below fifty a's
        with tempfile.TemporaryDirectory() as tmp:
            idx = make_index(tmp, rows)
            try:
                got = idx.semantic('water', 1, lambda x: x == 'b')
            finally:
                close_index(idx)
        self.assertEqual([g['doc_id'] for g in got], ['b'])

    def test_per_document_filter_fetches_few_texts(self):
        rows = [('a', vec(1.0))] * 3000 + [('b', vec(0.8, 0.6))] * 3
        with tempfile.TemporaryDirectory() as tmp:
            idx = make_index(tmp, rows)
            try:
                fetched = []
                idx._ro().set_trace_callback(lambda q: fetched.append(q) if 'text FROM chunk WHERE id=' in q else None)
                got = idx.semantic('water', 2, lambda x: x == 'b')
            finally:
                close_index(idx)
        self.assertEqual(len(got), 2)
        self.assertLessEqual(len(fetched), 4)


class Reload(unittest.TestCase):
    def test_a_search_during_a_reload_sees_matching_vectors_and_rows(self):
        """refresh() reloads when the indexer (another process) appended passages. A search while _load is between its
        steps must not see the new, longer vectors with the old, shorter list of active rows (IndexError)."""
        with tempfile.TemporaryDirectory() as tmp:
            idx = make_index(tmp, [('a', vec(1.0)), ('b', vec(1.0))])
            try:
                db = idx._db()
                db.execute('INSERT INTO chunk(id,doc_id,page,t,text,active) VALUES(3,?,1,3.0,?,1)', ('c', TEXT))
                db.close()
                with open(idx.vec_path, 'ab') as f:
                    np.array([vec(1.0)], dtype=np.float16).tofile(f)
                during = []

                class Midway:     # the reader _load uses, running a search when it starts reading the active rows
                    def __init__(self, real):
                        self.real = real

                    def execute(self, sql, *a):
                        if 'active=1' in sql:
                            try:
                                during.append([g['doc_id'] for g in idx.semantic('water', 5)])
                            except Exception as e:
                                during.append(e)
                        return self.real.execute(sql, *a)
                with mock.patch.object(retrieval, 'AVAILABLE', True):
                    idx._load(truncate=False, db=Midway(idx._ro()))
                    after = sorted(g['doc_id'] for g in idx.semantic('water', 5))
            finally:
                close_index(idx)
        self.assertEqual(len(during), 1)
        self.assertIsInstance(during[0], list, during[0])
        self.assertEqual(sorted(during[0]), ['a', 'b'])     # the index as it was until the reload is done
        self.assertEqual(after, ['a', 'b', 'c'])


def sqlite_error(message, code, name):
    """An OperationalError as SQLite raises it, with its result code (Python 3.11+ sets these from SQLite)."""
    e = sqlite3.OperationalError(message)
    e.sqlite_errorcode, e.sqlite_errorname = code, name
    return e


class Tracked(sqlite3.Connection):
    """Every connection the index opens, so a test can check none is left open but the one it returns."""
    opened = []

    def __init__(self, *a, **k):
        super().__init__(*a, **k)
        Tracked.opened.append(self)


class NoSharedMemory(Tracked):
    """A connection as on the Flatpak document portal or a network share: a file in WAL format cannot be used, because its
    wal-index needs shared memory, except by a connection in exclusive locking mode, which keeps that index in its own memory.
    It fails as SQLite does on the portal: SQLITE_IOERR_LOCK (the file system refuses the lock) at the first use of the file."""
    exclusive = False

    def execute(self, sql, *args):
        statement = sql.replace(' ', '').upper()
        if statement == 'PRAGMALOCKING_MODE=EXCLUSIVE':
            self.exclusive = True
        settings_only = statement.startswith(('PRAGMABUSY_TIMEOUT', 'PRAGMALOCKING_MODE'))    # these never read the file
        if not settings_only and not self.exclusive and self.wal_file():
            raise sqlite_error('disk I/O error', 3850, 'SQLITE_IOERR_LOCK')
        return super().execute(sql, *args)

    def executescript(self, script):
        if not self.exclusive and self.wal_file():
            raise sqlite_error('disk I/O error', 3850, 'SQLITE_IOERR_LOCK')
        return super().executescript(script)

    def wal_file(self):
        return self.path.is_file() and self.path.read_bytes()[18:20] == b'\x02\x02'     # the header's read and write versions: 2 is WAL


class RefusesTheSwitch(NoSharedMemory):
    """As NoSharedMemory, and SQLite then keeps WAL when asked for the rollback journal (it reports the mode it kept)."""

    def execute(self, sql, *args):
        if sql.replace(' ', '').upper() == 'PRAGMAJOURNAL_MODE=DELETE':
            return super().execute("SELECT 'wal'")
        return super().execute(sql, *args)


class QuickToGiveUp(Tracked):
    """An ordinary connection that waits 50 ms, not the index's 60 s, for a lock another connection holds."""

    def execute(self, sql, *args):
        if sql.replace(' ', '').upper().startswith('PRAGMABUSY_TIMEOUT'):
            sql = 'PRAGMA busy_timeout=50'
        return super().execute(sql, *args)


class Journal(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix='lastbook-journal-'))
        self.addCleanup(shutil.rmtree, self.tmp, ignore_errors=True)
        self.idx = retrieval.Index.__new__(retrieval.Index)
        self.idx.db_path = self.tmp / 'semantic.sqlite'
        Tracked.opened = []
        self.log = io.StringIO()                   # the app's log: the fallback says why, once
        stdout = mock.patch.object(sys, 'stdout', self.log)
        stdout.start()
        self.addCleanup(stdout.stop)

    def connections(self, factory):
        real = sqlite3.connect

        def connect(path, *a, **k):
            k.pop('timeout', None)
            con = real(path, *a, factory=factory, timeout=0.05, **k)
            con.path = Path(path)
            return con
        return mock.patch.object(retrieval.sqlite3, 'connect', connect)

    def assert_closed_but(self, *kept):
        open_ones = []
        for con in Tracked.opened:
            if con in kept:
                continue
            try:
                sqlite3.Connection.execute(con, 'SELECT 1')     # SQLite's own, past any simulated failure
                open_ones.append(con)
            except sqlite3.ProgrammingError:      # "Cannot operate on a closed database"
                pass
        self.assertEqual(open_ones, [], 'connections left open')

    def mode(self):
        con = sqlite3.connect(self.idx.db_path)
        try:
            return con.execute('PRAGMA journal_mode').fetchone()[0]
        finally:
            con.close()

    def make(self, rows=()):
        """The index file as an earlier start left it, in WAL, with these rows."""
        db = self.idx._journaled()
        db.executescript('CREATE TABLE t(x);')
        db.executemany('INSERT INTO t VALUES (?)', [(r,) for r in rows])
        db.close()
        self.assertEqual(self.mode(), 'wal')

    def test_wal_where_the_folder_holds_it(self):
        with self.connections(Tracked):
            db = self.idx._journaled()
        self.assertEqual(self.mode(), 'wal')
        self.assert_closed_but(db)
        db.close()

    def test_rollback_journal_where_it_cannot(self):
        with self.connections(NoSharedMemory):
            db = self.idx._journaled()
            db.executescript('CREATE TABLE t(x); INSERT INTO t VALUES (1);')
            self.assertEqual(db.execute('SELECT x FROM t').fetchone(), (1,))
        self.assert_closed_but(db)
        db.close()
        self.assertEqual(self.mode(), 'delete')
        self.assertIn('WAL is not possible in this folder (SQLITE_IOERR_LOCK)', self.log.getvalue())

    def test_an_index_already_in_wal_is_switched_and_kept(self):
        self.make([7])
        with self.connections(NoSharedMemory):
            db = self.idx._journaled()
            self.assertEqual(db.execute('SELECT x FROM t').fetchone(), (7,))
        self.assert_closed_but(db)
        db.close()
        self.assertEqual(self.mode(), 'delete')

    def test_a_refused_switch_stops_with_the_mode_sqlite_kept(self):
        self.make([7])
        with self.connections(RefusesTheSwitch), self.assertRaisesRegex(sqlite3.OperationalError, 'kept the wal journal'):
            self.idx._journaled()
        self.assert_closed_but()
        self.assertEqual(self.mode(), 'wal')

    def test_a_busy_database_is_raised_not_switched(self):
        setup = sqlite3.connect(self.idx.db_path, isolation_level=None)    # an index in the rollback journal, as after a fallback
        setup.executescript('CREATE TABLE t(x); INSERT INTO t VALUES (7);')
        setup.close()
        holder = sqlite3.connect(self.idx.db_path, isolation_level=None)
        holder.execute('BEGIN EXCLUSIVE')          # another process writing the index: the switch to WAL needs its lock
        try:
            with self.connections(QuickToGiveUp), self.assertRaises(sqlite3.OperationalError) as caught:
                self.idx._journaled()
        finally:
            holder.execute('ROLLBACK')
            holder.close()
        self.assertEqual(caught.exception.sqlite_errorname, 'SQLITE_BUSY')
        self.assertFalse(retrieval.no_shared_memory(caught.exception))
        self.assert_closed_but()
        self.assertEqual(self.mode(), 'delete')    # left as it was: a lock is not a reason to change the journal

if __name__ == '__main__':
    unittest.main()
