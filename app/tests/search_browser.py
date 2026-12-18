"""Browser checks of the search page and the toolbar's search box. Run: python3 -B app/tests/search_browser.py"""
import re

import ux_harness
from playwright.sync_api import expect


class Typing(ux_harness.LibraryTest):
    def test_a_pause_after_a_space_keeps_the_space(self):
        page = self.open('#/search')
        box = page.locator('#searchQ')
        box.click()
        page.keyboard.type('boil ', delay=30)
        page.wait_for_timeout(600)   # longer than the pause before results update
        page.keyboard.type('water', delay=30)
        expect(page).to_have_url(re.compile(r'#/search\?q=boil%20water$'))
        expect(box).to_have_value('boil water')
        expect(page.locator('#sres .results')).to_be_visible()

    def test_unfinished_input_method_text_is_not_searched(self):
        page = self.open('#/search')
        asked = []
        page.on('request', lambda r: asked.append(r.url))
        page.locator('#searchQ').click()
        cdp = page.context.new_cdp_session(page)
        for n in range(1, 5):
            cdp.send('Input.imeSetComposition', {'text': 'shui'[:n], 'selectionStart': n, 'selectionEnd': n})
            page.wait_for_timeout(100)
        page.wait_for_timeout(900)   # still choosing the character, longer than the pause before results update
        cdp.send('Input.insertText', {'text': '水'})
        expect(page).to_have_url(re.compile(r'#/search\?q=%E6%B0%B4$'))
        expect(page.locator('#searchQ')).to_have_value('水')
        self.assertEqual([u for u in asked if re.search(r'q=s(h|%|&|$)', u)], [])

    def test_leaving_while_choosing_a_character_does_not_search_it(self):
        page = self.open('#/search')
        page.locator('#searchQ').click()
        cdp = page.context.new_cdp_session(page)
        cdp.send('Input.imeSetComposition', {'text': 'shui', 'selectionStart': 4, 'selectionEnd': 4})
        page.evaluate('window.box = document.getElementById("searchQ")')
        page.evaluate('location.hash = "#/map"')
        page.wait_for_selector('#mapwrap')
        # A real input method ends its word as the search box goes, after the page has been left (the emulated one doesn't)
        page.evaluate('box.dispatchEvent(new CompositionEvent("compositionend", { data: "shui" }))')
        page.wait_for_timeout(900)   # longer than the pause before results update
        self.assertTrue(page.evaluate('location.hash.startsWith("#/map")'), page.url)


class Results(ux_harness.LibraryTest):
    def test_manual_results_do_not_wait_for_videos(self):
        page = self.open('#/search')
        self.delay(page, '**/api/find?*', 5, when=lambda url: 'kind=video' in url)
        self.addCleanup(page.unroute_all, behavior='ignoreErrors')   # a request still held when the test ends
        page.fill('#searchQ', 'boil water')
        page.press('#searchQ', 'Enter')
        expect(page.locator('#sres .results')).to_be_visible(timeout=1500)
        expect(page.locator('#svid .vcard').first).to_be_visible(timeout=8000)

    def test_nothing_found_says_so_once_everything_has_answered(self):
        page = self.open('#/search')
        self.delay(page, '**/api/find?*', 1.5, when=lambda url: 'kind=video' in url)
        self.addCleanup(page.unroute_all, behavior='ignoreErrors')   # a request still held when the test ends
        page.fill('#searchQ', 'zzqxv')
        page.press('#searchQ', 'Enter')
        with page.expect_response(lambda r: 'kind=video' in r.url):
            expect(page.locator('#sres')).to_have_text('Searching…')
        expect(page.locator('#sres .empty')).to_contain_text('No results for “zzqxv”')

    def test_results_are_announced(self):
        page = self.open('#/search')
        status = page.locator('main [role=status]')
        page.fill('#searchQ', 'zzqxv')
        page.press('#searchQ', 'Enter')
        expect(status).to_have_text('No results for “zzqxv”')
        page.fill('#searchQ', 'boil water')
        page.press('#searchQ', 'Enter')
        expect(status).to_have_text('Results for “boil water”')

    def test_the_chosen_kind_is_marked_current(self):
        page = self.open('#/search?q=water&kind=video')
        expect(page.locator('#kinds a[aria-current="true"]')).to_have_count(1)
        expect(page.locator('#kinds a[aria-current="true"]')).to_have_attribute('data-kind', 'video')
        expect(page.locator('#kinds a[aria-pressed]')).to_have_count(0)


class Status(ux_harness.LibraryTest):
    def test_a_search_that_fails_says_so_to_a_screen_reader(self):
        page = self.open('#/search')
        page.route('**/api/find?*', lambda r: r.fulfill(status=503, content_type='application/json', body='{"error": "busy"}'))
        page.evaluate('location.hash = "#/search?q=fictional%20failure&kind=video"')
        expect(page.locator('#sres')).to_contain_text('Search isn’t responding')
        expect(page.locator('#sstat')).to_have_text('Search isn’t responding for “fictional failure”')

    def test_results_from_another_part_are_still_announced_when_one_fails(self):
        page = self.open('#/search')
        page.route('**/api/find?*', lambda r: r.fulfill(status=503, body='{}') if 'kind=read' in r.request.url else r.continue_())
        page.evaluate('location.hash = "#/search?q=boil%20water"')
        expect(page.locator('#sres')).to_contain_text('Search isn’t responding')   # the manuals failed
        expect(page.locator('#svid .vcard').first).to_be_visible(timeout=8000)   # the videos answered
        expect(page.locator('#sstat')).to_have_text('Results for “boil water”')


class Toolbar(ux_harness.LibraryTest):
    def test_typing_in_the_toolbar_survives_a_page_finishing(self):
        page = self.open('#/guides')
        self.delay(page, '**/api/videos', 2.5)
        self.addCleanup(page.unroute_all, behavior='ignoreErrors')   # a request still held when the test ends
        page.click('.side a[data-nav=videos]')
        page.click('#topQ')
        page.keyboard.type('bleeding')
        expect(page.locator('#vrows .loading')).to_have_count(0, timeout=8000)
        page.evaluate('new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r)))')   # the route ends after the page renders
        expect(page.locator('#topQ')).to_have_value('bleeding')
        expect(page.locator('#topQ')).to_be_focused()

    def test_a_search_from_the_toolbar_opens_the_results(self):
        page = self.open('#/guides')
        page.click('#topQ')
        page.keyboard.type('boil water')
        page.keyboard.press('Enter')
        expect(page.locator('#sres .results')).to_be_visible()
        expect(page.locator('#searchQ')).to_have_value('boil water')
        expect(page.locator('#pageTop')).to_be_focused()   # the page, as after any new page


if __name__ == '__main__':
    ux_harness.main()
