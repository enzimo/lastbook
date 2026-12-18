"""Opening Videos reads the catalog once, not once a video: on a 2,000-video library that was over half a second a page."""
import importlib.util
import json
import sys
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))
EXTRA = 40  # more videos than the harness has, to show the work does not grow with them
HAVE_PDFIUM = importlib.util.find_spec('pypdfium2') is not None   # ux_harness writes its PDFs with it when imported
if HAVE_PDFIUM:
    import ux_harness
    _lib = ux_harness.DATA / 'library-data'
    _recs = json.loads((_lib / 'catalog.json').read_text(encoding='utf-8'))
    _recs += [{'id': f'extra-{n}', 'kind': 'video', 'title': f'Extra video {n}', 'publisher': 'Test channel',
               'collection': 'Test videos', 'category': ('first-aid', 'water-treatment', 'knots', '')[n % 4],
               'path': f'videos/extra-{n}.webm', 'duration': 60 * n} for n in range(EXTRA)]
    (_lib / 'catalog.json').write_text(json.dumps(_recs), encoding='utf-8')
    server = ux_harness.server


def setUpModule():
    if not HAVE_PDFIUM:
        raise unittest.SkipTest('needs pypdfium2')


class CatalogReads(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        # another test module may have imported server first, on its own library
        cls.enterClassContext(mock.patch.object(server, 'LIB', _lib))
        cls.enterClassContext(mock.patch.dict(server._cat, mtime=None))
        server.init(no_index=True)

    def reads(self, call):
        real, n = server.catalog, [0]

        def counted():
            n[0] += 1
            return real()
        server.catalog = counted
        try:
            call()
        finally:
            server.catalog = real
        return n[0]

    def test_the_catalog_is_really_counted(self):
        self.assertGreater(self.reads(lambda: server.public(server.catalog()['by_id']['video-1'])), 0)

    def test_opening_videos_reads_the_catalog_a_few_times(self):
        self.assertGreater(len(server.catalog()['by_id']), EXTRA)
        for name, call in (('/api/videos', server.videos_home),
                           ('/api/videos/all', lambda: server.videos_list('all')),
                           ('/api/videos/all?sort=new', lambda: server.videos_list('all', sort='new')),
                           ('/api/videos/health', lambda: server.videos_list('health')),
                           ('/api/videos/guides', lambda: server.videos_list('guides')),
                           ('/api/videos/related/video-1', lambda: server.videos_related('video-1'))):
            with self.subTest(name):
                self.assertLess(self.reads(call), 5)


if __name__ == '__main__':
    unittest.main()
