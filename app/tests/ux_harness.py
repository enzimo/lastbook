"""A small library that the web app can really use, served by server.py, for Playwright checks of the interface.

The bridge fixture (fixture.py) holds byte patterns for the safety checks; nothing in it renders or plays. This one
holds real PDFs (blank pages, with page text), a playable video with captions, saved pages that link to each other,
and a catalog record for every document a shipped guide cites, so the guides show their readings.
It is built in a temporary folder for each test run and holds no third-party content.

Use it from a `*_browser.py` file:

    import ux_harness
    class Reader(ux_harness.LibraryTest):
        def test_something(self):
            page = self.open('#/read/manual?p=3')
            ...
    if __name__ == '__main__':
        ux_harness.main()

Run with the optional Playwright development tool and a Chrome or Chromium:
    python3 -B app/tests/<name>_browser.py [--chromium /path/to/chromium]
Without --chromium it uses CHROME, then a Chrome or Chromium on the PATH, then Playwright's own browser.
Without Playwright the tests are skipped.

`fixtures/ux-clip.webm` is a 150-second, 32x18, one-frame-per-second VP9 video with no sound (4.5 KB), made with:
    ffmpeg -f lavfi -i color=c=0x336699:s=32x18:r=1:d=150 -c:v libvpx-vp9 -b:v 1k -g 10 ux-clip.webm
"""
import argparse
import contextlib
import json
import os
import shutil
import sqlite3
import sys
import tempfile
import threading
import unittest
from http.server import ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIP = Path(__file__).resolve().parent / 'fixtures' / 'ux-clip.webm'
CHROMIUM = None   # set by main() from --chromium

MANUAL_PAGES = 12
VIDEOS = 8          # more than a browser's six connections to one server
CUES = 150          # one caption a second, the length of the clip


def _pdf(path, pages, size=(595, 842)):
    import pypdfium2
    pdf = pypdfium2.PdfDocument.new()
    try:
        for _ in range(pages):
            pdf.new_page(*size)
        pdf.save(str(path))
    finally:
        pdf.close()


def build(data):
    """Write the library into `data` (a new, empty folder) and return it."""
    lib = data / 'library-data'
    for d in ('documents', 'pages', 'videos', 'transcripts', 'text', 'collections', 'assets'):
        (lib / d).mkdir(parents=True, exist_ok=True)
    (data / 'derived').mkdir(exist_ok=True)
    recs, rows = [], []

    def document(rid, title, pages, words=''):
        path = f'documents/{rid}.pdf'
        _pdf(lib / path, pages)
        texts = [f'{title}, page {n}. {words}'.strip() for n in range(1, pages + 1)]
        (lib / 'text' / f'{rid}.txt').write_text('\n\f\n'.join(texts), encoding='utf-8')
        recs.append({'id': rid, 'kind': 'pdf', 'title': title, 'publisher': 'Test publisher', 'collection': 'Test manuals',
                     'category': 'first-aid', 'path': path, 'bytes': (lib / path).stat().st_size, 'pages': pages,
                     'text_path': f'text/{rid}.txt'})
        rows.extend((rid, title, 'Test manuals', 'first-aid', path, n, t) for n, t in enumerate(texts, 1))

    document('manual', 'Field first aid manual', MANUAL_PAGES, 'boil water for one minute to make it safe to drink')
    document('wide', 'Wide map sheet', 2)

    # every document a shipped guide cites, long enough for the page it cites
    cited = {}

    def walk(o):
        if isinstance(o, dict):
            if o.get('doc'):
                cited[o['doc']] = max(cited.get(o['doc'], 1), int(o.get('page') or 1))
            for v in o.values():
                walk(v)
        elif isinstance(o, list):
            for v in o:
                walk(v)
    for f in sorted((ROOT / 'content' / 'topics').glob('*.json')):
        walk(json.loads(f.read_text(encoding='utf-8')))
    for rid, pages in sorted(cited.items()):
        if rid not in {r['id'] for r in recs}:
            document(rid, f'Cited source {rid}', pages)

    # saved web pages that link to each other
    for name, nxt in (('a', 'b'), ('b', 'c'), ('c', None)):
        link = f'<p><a href="{nxt}.html">Next saved page</a></p>' if nxt else ''
        (lib / 'pages' / f'{name}.html').write_text(f'<!doctype html><title>Saved {name}</title><h1>Saved page {name}</h1>'
                                                    f'<p>Lifting water by hand, part {name}.</p>{link}', encoding='utf-8')
    recs.append({'id': 'saved', 'kind': 'html', 'title': 'Lifting water by hand', 'publisher': 'Test publisher',
                 'collection': 'Test pages', 'category': 'water', 'path': 'pages/a.html',
                 'bytes': (lib / 'pages' / 'a.html').stat().st_size})
    rows.append(('saved', 'Lifting water by hand', 'Test pages', 'water', 'pages/a.html', 1, 'lifting water by hand pump'))

    # videos: copies, never links (the server refuses a file with more than one name)
    vtt = 'WEBVTT\n\n' + ''.join(f'00:{n // 60:02d}:{n % 60:02d}.000 --> 00:{(n + 1) // 60:02d}:{(n + 1) % 60:02d}.000\n'
                                 f'Caption {n} about water and fire\n\n' for n in range(CUES))
    for n in range(1, VIDEOS + 1):
        vid, path = f'video-{n}', f'videos/clip-{n}.webm'
        shutil.copyfile(CLIP, lib / path)
        (lib / 'transcripts' / f'clip-{n}.vtt').write_text(vtt, encoding='utf-8')
        title = f'Test video {n}: {"tourniquet" if n == 1 else "water"} basics'
        recs.append({'id': vid, 'kind': 'video', 'title': title, 'publisher': 'Test channel', 'collection': 'Test videos',
                     'category': 'first-aid', 'path': path, 'bytes': CLIP.stat().st_size, 'duration': 150,
                     'captions': [f'transcripts/clip-{n}.vtt']})
        rows.append((vid, title, 'Test videos', 'first-aid', path, None, title))

    (lib / 'catalog.json').write_text(json.dumps(recs), encoding='utf-8')
    (lib / 'summary.json').write_text(json.dumps({'resources': len(recs)}), encoding='utf-8')
    con = sqlite3.connect(lib / 'search.sqlite')
    try:
        con.execute('CREATE VIRTUAL TABLE pages USING fts5(doc_id UNINDEXED,title,collection,category,path UNINDEXED,'
                    'page UNINDEXED,body,tokenize="unicode61")')
        con.executemany('INSERT INTO pages VALUES (?,?,?,?,?,?,?)', rows)
        con.commit()
    finally:
        con.close()
    return data


_scratch = tempfile.TemporaryDirectory(prefix='lastbook-ux-')
DATA = build(Path(_scratch.name) / 'LastbookData')
os.environ['LASTBOOK_DATA'] = str(DATA)
sys.path[:0] = [str(ROOT)]
import server  # noqa: E402  (reads LASTBOOK_DATA when imported)

# init() renders page previews in a background thread; at exit that thread could still be reading the PDFs while the
# temporary library is deleted, which crashes PDFium. The tests don't need the previews made ahead.
server.prewarm_previews = lambda: None


@contextlib.contextmanager
def serve():
    with ThreadingHTTPServer(('127.0.0.1', 0), server.Handler) as http:
        worker = threading.Thread(target=http.serve_forever, daemon=True)
        worker.start()
        try:
            yield f'http://127.0.0.1:{http.server_port}'
        finally:
            http.shutdown()
            worker.join()


def chromium_path():
    found = CHROMIUM or os.environ.get('CHROME')
    for name in ('chromium', 'chromium-browser', 'google-chrome', 'google-chrome-stable'):
        found = found or shutil.which(name)
    return found   # None: Playwright's own browser


class LibraryTest(unittest.TestCase):
    """One server and one browser for the class; a fresh browser profile (storage, history) for each page."""

    @classmethod
    def setUpClass(cls):
        try:
            from playwright.sync_api import sync_playwright
        except ImportError:
            raise unittest.SkipTest('Playwright is not installed')
        server.init(no_index=True)
        cls.origin = cls.enterClassContext(serve())
        runtime = cls.enterClassContext(sync_playwright())
        cls.browser = runtime.chromium.launch(executable_path=chromium_path(), args=['--no-proxy-server'])
        cls.addClassCleanup(cls.browser.close)

    def open(self, route='#/guides', width=1280, height=850, phone=False, storage=None, wait='main h1'):
        """A page on `route` in a new profile. phone: a touch screen at 3x. storage: localStorage to start with.
        Page errors fail the test."""
        options = dict(viewport={'width': width, 'height': height})
        if phone:
            options.update(has_touch=True, is_mobile=True, device_scale_factor=3)
        context = self.browser.new_context(**options)
        self.addCleanup(context.close)
        if storage:
            context.add_init_script('(s => { if (!sessionStorage.getItem("ux.seeded")) { sessionStorage.setItem("ux.seeded", "1");'
                                    ' for (const [k, v] of Object.entries(s)) localStorage.setItem(k, v) } })'
                                    f'({json.dumps({k: v if isinstance(v, str) else json.dumps(v) for k, v in storage.items()})})')
        page = context.new_page()
        page.set_default_timeout(8000)
        errors = []
        page.on('pageerror', lambda e: errors.append(str(e)))
        self.addCleanup(lambda: self.assertEqual(errors, [], 'errors in the page'))
        page.goto(self.origin + '/' + route)
        if wait:
            page.wait_for_selector(wait)
        return page

    def delay(self, page, pattern, seconds, when=lambda url: True):
        """Answer requests matching `pattern` (a glob) only after `seconds`, when `when(url)` holds.
        A request still held when the test ends is let go without an error."""
        def handle(route):
            if when(route.request.url):
                page.wait_for_timeout(seconds * 1000)
            route.continue_()
        page.route(pattern, handle)
        self.addCleanup(page.unroute_all, behavior='ignoreErrors')


def main():
    global CHROMIUM
    ap = argparse.ArgumentParser(add_help=False)
    ap.add_argument('--chromium')
    known, rest = ap.parse_known_args()
    CHROMIUM = known.chromium
    unittest.main(argv=[sys.argv[0]] + rest)
