"""The Videos page search: the words as typed find their titles beside related ones."""
import importlib.util
import sys
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))
HAVE_PDFIUM = importlib.util.find_spec('pypdfium2') is not None   # ux_harness writes its PDFs with it when imported
if HAVE_PDFIUM:
    import ux_harness
    server = ux_harness.server


def setUpModule():
    if not HAVE_PDFIUM:
        raise unittest.SkipTest('needs pypdfium2')


class VideosSearch(unittest.TestCase):
    def setUp(self):
        self.enterContext(mock.patch.object(server, 'LIB', ux_harness.DATA / 'library-data'))   # another test module may have imported server first
        self.enterContext(mock.patch.dict(server._cat, mtime=None))
        server.init(no_index=True)
        real = server.catalog()
        extra = {f'power-{n}': {**real['by_id']['video-1'], 'id': f'power-{n}', 'title': title}
                 for n, title in enumerate(('When there is a power cut', 'How to handle an outage'))}
        cat = {**real, 'by_id': {**real['by_id'], **extra}}   # this test's own catalog: the shared library stays as it is
        self.enterContext(mock.patch.object(server, 'catalog', return_value=cat))

    def test_the_words_typed_find_their_title_beside_related_ones(self):
        titles = {v['title'] for v in server.videos_list('all', q='power cut')['items']}
        self.assertEqual(titles, {'When there is a power cut', 'How to handle an outage'})


if __name__ == '__main__':
    unittest.main()
