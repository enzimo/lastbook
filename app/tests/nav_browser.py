"""Browser checks that a page the person has left lets go of the browser and stops acting.

A browser opens at most six connections to one server. A page that is gone but still holds them makes the next page wait,
with nothing on screen to say why. Run: python3 -B app/tests/nav_browser.py (see ux_harness.py).
"""
import re
import time

import ux_harness
from playwright.sync_api import expect

GUIDES = 'What do you need?'


class LeftPages(ux_harness.LibraryTest):

    def test_leaving_the_map_cancels_its_requests(self):
        page = self.open('#/guides')
        self.delay(page, '**/api/map/**', 4)
        self.addCleanup(page.unroute_all, behavior='ignoreErrors')
        pending = set()
        page.on('request', lambda r: '/api/map/' in r.url and pending.add(r))
        page.on('requestfinished', lambda r: pending.discard(r))
        page.on('requestfailed', lambda r: pending.discard(r))
        page.click('.side [data-nav=map]')
        expect(page.locator('main h1')).to_have_text('Map & nearby help')
        page.wait_for_timeout(500)
        self.assertTrue(pending, 'the map asked for nothing')
        page.click('.side [data-nav=guides]')
        expect(page.locator('main h1')).to_have_text(GUIDES)
        end = time.monotonic() + 1
        while pending and time.monotonic() < end:
            page.wait_for_timeout(50)
        self.assertEqual(sorted(r.url for r in pending), [], 'map requests still open after leaving the map')


    def test_a_video_left_behind_lets_go_of_its_file(self):
        # A played video that is paused and taken off the page keeps its file open until the browser tidies up; six of
        # them hold every connection. The clips here are small enough to load whole, so check the players directly.
        page = self.open('#/guides')
        page.evaluate("""() => { window.players = [];
            new MutationObserver(() => document.querySelectorAll('video').forEach(v => players.includes(v) || players.push(v)))
              .observe(document, { childList: true, subtree: true }) }""")
        for n in range(1, 7):
            page.evaluate(f"location.hash = '#/watch/video-{n}'")
            expect(page.locator('#vid')).to_have_attribute('src', f'/videos/clip-{n}.webm')
            page.evaluate("""() => new Promise(ok => { const v = document.querySelector('#vid'); v.muted = true;
                v.addEventListener('playing', ok, { once: true }); v.play() })""")
        start = time.monotonic()
        page.click('.side [data-nav=guides]')
        expect(page.locator('main h1')).to_have_text(GUIDES, timeout=2000)
        self.assertLess(time.monotonic() - start, 2)
        left = page.evaluate("players.filter(v => !v.isConnected).map(v => [v.networkState, v.readyState])")
        self.assertEqual(left, [[0, 0]] * 6, 'players left behind still hold their file (networkState, readyState)')


    def test_a_page_left_in_text_view_leaves_the_arrow_keys_alone(self):
        page = self.open('#/guides')
        self.delay(page, '**/api/page/manual/3', 2)
        page.evaluate("location.hash = '#/read/manual?p=3&view=text'")
        expect(page.locator('main h1')).to_have_text('Field first aid manual')
        with page.expect_request_finished(lambda r: '/api/page/manual/3' in r.url, timeout=5000):
            page.click('.side [data-nav=guides]')
            expect(page.locator('main h1')).to_have_text(GUIDES)
        page.wait_for_timeout(300)   # the text came after the person left: give the old page time to act on it
        for start in ('#pageTop', 'main a'):
            page.locator(start).first.focus()
            page.keyboard.press('ArrowRight')
            page.wait_for_timeout(100)
            self.assertEqual(page.evaluate('location.hash'), '#/guides', f'ArrowRight from {start} turned a page of the manual')


    def test_typing_in_search_then_leaving_stays_left(self):
        page = self.open('#/search')
        page.fill('#searchQ', 'burn')
        page.click('.side [data-nav=guides]')
        expect(page.locator('main h1')).to_have_text(GUIDES)
        page.wait_for_timeout(1000)   # longer than the pause before an as-you-type search
        self.assertEqual(page.evaluate('location.hash'), '#/guides')
        expect(page.locator('main h1')).to_have_text(GUIDES)

    def test_typing_in_search_then_choosing_a_kind_keeps_the_kind(self):
        page = self.open('#/search?q=water')
        expect(page.locator('#kinds [data-kind=video]')).to_have_attribute('href', '#/search?q=water&kind=video')
        page.fill('#searchQ', 'burn')
        page.click('#kinds [data-kind=video]')
        expect(page.locator('#kinds [data-kind=video]')).to_have_class(re.compile(r'\bon\b'))
        page.wait_for_timeout(1000)   # longer than the pause before an as-you-type search
        self.assertEqual(page.evaluate('location.hash'), '#/search?q=water&kind=video')


if __name__ == '__main__':
    ux_harness.main()
