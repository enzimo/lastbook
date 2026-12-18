"""Guides: coming back puts you where you were, and a guide waits while the next page loads.

    python3 -B app/tests/guides_browser.py [--chromium /path/to/chromium]
"""
import json

import ux_harness
from playwright.sync_api import expect

PHONE, WIDE = dict(width=390, height=844, phone=True), dict(width=1280, height=800)
# resolves once the window has not scrolled for half a second: restoreScroll and a late jump have both had their turn
SETTLED = """() => new Promise(done => { let y = scrollY, t = performance.now();
  const f = () => { if (scrollY !== y) { y = scrollY; t = performance.now() } if (performance.now() - t > 500) done(scrollY); else requestAnimationFrame(f) };
  requestAnimationFrame(f) })"""


def go(page, h):
    page.evaluate('h => location.hash = h', h)


def tap(page, el):
    """Click where `el` is on screen, as a person does (Playwright's own click first scrolls a sticky element to where it would be)."""
    x, y = el.evaluate('e => { const r = e.getClientRects()[0]; return [r.x + r.width / 2, r.y + r.height / 2] }')   # a link may wrap
    page.mouse.click(x, y)


def live(page, selector):
    """Whether `selector` takes taps (nothing around it is inert)."""
    return page.evaluate('s => !document.querySelector(s).closest("[inert]")', selector)


class ComingBack(ux_harness.LibraryTest):
    def guide_with_bleeding_open(self, size):
        page = self.open('#/videos', **size)
        go(page, '#/t/hurt')
        page.click('[data-choice="bleeding"]')
        expect(page).to_have_url(self.origin + '/#/t/hurt/bleeding')
        expect(page.locator('#c-bleeding.open')).to_be_visible()
        page.evaluate(SETTLED)
        return page

    def scroll_to_a_warning(self, page):
        """Scroll far down, to a warning's source, and return where the window is."""
        links = page.locator('.limits .lim-src a')
        links.first.evaluate('a => a.scrollIntoView({ block: "center" })')
        if page.viewport_size['width'] >= 1050:   # the warnings stay beside the guide (sticky): go to its end
            page.evaluate('scrollTo(0, document.scrollingElement.scrollHeight)')
        y0 = page.evaluate(SETTLED)
        on_screen = links.evaluate_all('as => as.findIndex(a => { const r = a.getClientRects()[0]; return r.top > 80 && r.bottom < innerHeight })')
        self.assertGreaterEqual(on_screen, 0)
        link = links.nth(on_screen)
        self.assertGreater(y0 - page.evaluate('scrollY + document.getElementById("c-bleeding").getBoundingClientRect().top'), 500)
        return link, y0

    def assert_back_at(self, page, y0, choice='bleeding'):
        expect(page.locator(f'#c-{choice}.open')).to_be_visible()
        self.assertLessEqual(abs(page.evaluate(SETTLED) - y0), 2)

    def test_back_into_a_guide_returns_to_the_place_not_the_open_situation(self):
        for size in (PHONE, WIDE):
            with self.subTest(width=size['width']):
                page = self.guide_with_bleeding_open(size)
                link, y0 = self.scroll_to_a_warning(page)
                tap(page, link)
                page.wait_for_selector('main .rtitle')
                page.go_back()
                expect(page).to_have_url(self.origin + '/#/t/hurt/bleeding')
                self.assert_back_at(page, y0)

    def test_reload_of_a_guide_returns_to_the_place_not_the_open_situation(self):
        for size in (PHONE, WIDE):
            with self.subTest(width=size['width']):
                page = self.guide_with_bleeding_open(size)
                _, y0 = self.scroll_to_a_warning(page)
                page.reload()
                page.wait_for_selector('main h1')
                self.assert_back_at(page, y0)

    def test_a_link_to_a_situation_still_opens_at_it(self):
        for size in (PHONE, WIDE):
            with self.subTest(width=size['width']):
                page = self.open('#/t/hurt/bleeding', **size)
                expect(page.locator('#c-bleeding.open')).to_be_visible()
                page.evaluate(SETTLED)
                self.assertGreater(page.evaluate('scrollY'), 200)
                self.assertLess(abs(page.evaluate('document.getElementById("c-bleeding").getBoundingClientRect().top')), 120)

    def test_back_and_reload_keep_shown_warnings_open(self):
        for size in (PHONE, WIDE):
            with self.subTest(width=size['width']):
                page = self.open('#/videos', **size)
                go(page, '#/t/hurt')
                page.click('.limits summary:has-text("Show all")')
                more = page.locator('.limits details')
                expect(more).to_have_attribute('open', '')
                link = more.locator('.lim-src a').last
                link.evaluate('a => a.scrollIntoView({ block: "center" })')
                y0 = page.evaluate(SETTLED)
                tap(page, link)
                page.wait_for_selector('main .rtitle')
                page.go_back()
                page.wait_for_selector('.limits details')
                expect(more).to_have_attribute('open', '')
                self.assertLessEqual(abs(page.evaluate(SETTLED) - y0), 2)
                page.reload()
                page.wait_for_selector('.limits details')
                expect(more).to_have_attribute('open', '')
                self.assertLessEqual(abs(page.evaluate(SETTLED) - y0), 2)


class DamagedState(ux_harness.LibraryTest):
    def test_the_app_opens_when_the_stored_open_sections_cannot_be_read(self):
        # each: sg.opened as stored, with a saved place and a reload's history entry, so the page restores the sections it had open
        for stored in ('{"#/t/hurt": [tr', '{"#/t/hurt": "open"}', 'null'):
            with self.subTest(stored=stored):
                context = self.browser.new_context(viewport={'width': 390, 'height': 844})
                self.addCleanup(context.close)
                context.add_init_script('(s => { if (!sessionStorage.getItem("ux.seeded")) { sessionStorage.setItem("ux.seeded", "1");'
                                        ' sessionStorage.setItem("sg.opened", s); sessionStorage.setItem("sg.scroll", JSON.stringify({ "#/t/hurt": 300 }));'
                                        ' history.replaceState({ lb: 0 }, "") } })'
                                        f'({json.dumps(stored)})')
                page = context.new_page()
                errors = []
                page.on('pageerror', lambda e: errors.append(str(e)))
                page.goto(self.origin + '/#/t/hurt')
                expect(page.locator('main h1')).to_be_visible()
                expect(page.locator('[data-choice="bleeding"]')).to_be_visible()
                self.assertEqual(errors, [])


class WhileLoading(ux_harness.LibraryTest):
    def slow_guide(self):
        page = self.open('#/t/hurt/bleeding', **PHONE)
        self.delay(page, '**/api/doc/**', 1.5)
        page.evaluate(SETTLED)   # the link has put the situation at the top
        card = page.locator('#c-bleeding .rcards a[href^="#/read/"]').first
        for el in (page.locator('[data-choice="bleeding"]'), card):   # both on screen, where a tap lands
            self.assertTrue(el.evaluate('e => { const r = e.getClientRects()[0]; return e.contains(document.elementFromPoint(r.x + r.width / 2, r.y + r.height / 2)) }'))
        return page, card

    def test_tapping_the_situation_while_a_reading_loads_keeps_the_reading_address(self):
        page, card = self.slow_guide()
        with page.expect_request('**/api/doc/**'):   # the reading has begun to load
            tap(page, card)
        tap(page, page.locator('[data-choice="bleeding"]'))
        page.wait_for_selector('main .rtitle')
        self.assertTrue(page.evaluate('location.hash').startswith('#/read/'))
        page.reload()
        page.wait_for_selector('main .rtitle')

    def test_tapping_a_reading_twice_still_goes_back_to_the_guide(self):
        page, card = self.slow_guide()
        with page.expect_request('**/api/doc/**'):
            tap(page, card)
        tap(page, card)
        page.wait_for_selector('main .rtitle')
        back = page.locator('main .rtop a.back')
        expect(back).to_have_text(page.evaluate('SHORT.hurt'))
        self.assertEqual(back.get_attribute('href'), '#/t/hurt/bleeding')

    def test_the_guide_takes_taps_again_when_the_next_page_fails_or_is_passed(self):
        page, _ = self.slow_guide()
        go(page, '#/read/nothing-here')
        page.wait_for_function('() => document.querySelector("[data-choice=bleeding]")?.closest("[inert]")')   # loading
        expect(page.locator('main')).to_contain_text('This page could not be opened', timeout=10000)
        self.assertTrue(live(page, 'main .empty, main > *'))
        go(page, '#/t/hurt')
        page.wait_for_selector('[data-choice="bleeding"]')
        with page.expect_response('**/api/doc/manual'):
            go(page, '#/read/manual')
            go(page, '#/t/hurt/bleeding')   # passed by the guide before the reading has loaded
        expect(page.locator('#c-bleeding.open')).to_be_visible()
        self.assertTrue(live(page, '[data-choice="bleeding"]'))
        self.assertEqual(page.evaluate('document.querySelectorAll("[inert]").length'), 0)

    def test_a_page_still_filling_in_takes_taps(self):
        page = self.open('#/t/hurt', **PHONE)
        self.delay(page, '**/api/videos', 1.5)
        go(page, '#/guides')
        page.wait_for_selector('#bigQ')
        self.assertEqual(page.locator('#homeVideos').inner_text().strip(), '')   # the videos are still coming
        self.assertTrue(live(page, '#bigQ'))
        page.fill('#bigQ', 'burn', timeout=1000)
        page.wait_for_selector('#homeVideos .vcard, #homeVideos a')   # let the slow answer finish before the page closes


if __name__ == '__main__':
    ux_harness.main()
