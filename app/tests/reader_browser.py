"""Reading a document (#/read/<id>) in a real browser, over the small library in ux_harness.

    python3 -B app/tests/reader_browser.py [--chromium /path/to/chromium]
"""
import io

import ux_harness
from playwright.sync_api import expect

NEXT = '.rbar a.nav:not(.plain)'


class Pager(ux_harness.LibraryTest):
    def test_next_keeps_the_way_back(self):
        page = self.open('#/read/manual?p=3&from=%23%2Ft%2Fwater', width=390, height=844)
        back = page.locator('main a[data-back]')
        for n in (4, 5, 6):
            page.locator(NEXT).click()
            expect(page.locator('#pg')).to_have_value(str(n))
        expect(back).to_have_attribute('href', '#/t/water')
        expect(back).to_have_text('Drinking water')
        self.assertLess(len(page.evaluate('location.hash')), 60)
        back.click()
        page.wait_for_function('location.hash === "#/t/water"')

    def test_pages_still_turn_when_storage_is_full(self):
        page = self.open('#/read/manual?p=3', width=390, height=844)
        page.evaluate("""() => { const set = Storage.prototype.setItem;
            Storage.prototype.setItem = function (k, v) { if (k === 'sg.scroll') throw new DOMException('full', 'QuotaExceededError'); return set.call(this, k, v) } }""")
        page.locator(NEXT).click()
        expect(page.locator('#pg')).to_have_value('4')
        expect(page.locator('img.pageimg')).to_have_attribute('alt', 'Page 4 of Field first aid manual')


class Touch(ux_harness.LibraryTest):
    def touch(self, page, *steps):
        """Each step is ('touchStart'|'touchMove'|'touchEnd', [(x, y), ...]): the fingers down after it."""
        cdp = page.context.new_cdp_session(page)
        for kind, points in steps:
            cdp.send('Input.dispatchTouchEvent', {'type': kind, 'touchPoints': [{'x': x, 'y': y, 'id': i} for i, (x, y) in enumerate(points)]})

    def pinch(self, page, step=10):
        """Two fingers land and spread 12 steps each, then lift one at a time."""
        x, y = 195, 400
        steps = [('touchStart', [(x - 10, y)]), ('touchStart', [(x - 10, y), (x + 10, y)])]
        steps += [('touchMove', [(x - 10 - step * s, y), (x + 10 + step * s, y)]) for s in range(1, 13)]
        self.touch(page, *steps, ('touchMove', [(x - 10 - step * 12, y)]), ('touchEnd', []))

    def swipe(self, page):
        """One finger, 200 pixels from right to left."""
        x, y = 300, 400
        self.touch(page, ('touchStart', [(x, y)]), *[('touchMove', [(x - 20 * s, y)]) for s in range(1, 11)], ('touchEnd', []))

    def reading(self):
        page = self.open('#/read/manual?p=3', width=390, height=844, phone=True)
        page.wait_for_function('document.querySelector("img.pageimg").complete')
        return page

    def test_a_pinch_does_not_turn_the_page(self):
        page = self.reading()
        self.pinch(page)
        page.wait_for_timeout(300)   # a page turn would have happened by now
        self.assertIn('p=3', page.evaluate('location.hash'))

    def test_moving_around_a_zoomed_page_does_not_turn_it(self):
        page = self.reading()
        self.pinch(page, step=6)   # a little: zoomed in far, a 200-pixel swipe is too short to turn a page anyway
        page.wait_for_function('visualViewport.scale > 1.01')
        self.swipe(page)
        page.wait_for_timeout(300)
        self.assertIn('p=3', page.evaluate('location.hash'))

    def test_a_swipe_turns_the_page(self):
        page = self.reading()
        self.swipe(page)
        expect(page.locator('#pg')).to_have_value('4')
        self.assertEqual(page.evaluate('scrollX'), 0)


class Sharp(ux_harness.LibraryTest):
    def test_page_image_is_sharp_on_a_phone(self):
        for dpr in (2, 3):
            context = self.browser.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=dpr)
            self.addCleanup(context.close)
            page = context.new_page()
            page.goto(self.origin + '/#/read/manual?p=5')
            page.wait_for_function('(i => i && i.complete && i.naturalWidth)(document.querySelector("img.pageimg"))')
            shown, natural = page.evaluate('(i => [i.getBoundingClientRect().width, i.naturalWidth])(document.querySelector("img.pageimg"))')
            widest = 1600 * 595 / 842   # the server makes the longer side at most 1600 pixels
            self.assertGreaterEqual(natural, min(shown * dpr, widest) * 0.95, f'at {dpr}x')


class SavedPage(ux_harness.LibraryTest):
    def test_back_leaves_a_saved_page_after_following_its_links(self):
        page = self.open('#/search?q=lifting', width=390, height=844)
        page.locator('main a[href^="#/read/saved"]').first.click()
        frame = page.frame_locator('#docbody iframe')
        expect(frame.locator('h1')).to_have_text('Saved page a')   # the frame has its page before its link is followed
        for name in 'bc':
            frame.locator('a').click()
            expect(frame.locator('h1')).to_have_text('Saved page ' + name)
        page.locator('main a[data-back]').click()
        page.wait_for_function('location.hash.startsWith("#/search")')


class Print(ux_harness.LibraryTest):
    def test_one_page_prints_on_one_sheet(self):
        import pypdfium2
        page = self.open('#/read/manual?p=3')
        page.wait_for_function('(i => i && i.complete && i.naturalWidth)(document.querySelector("img.pageimg"))')
        page.emulate_media(media='print')
        pdf = pypdfium2.PdfDocument(io.BytesIO(page.pdf(format='A4')))
        try:
            self.assertEqual(len(pdf), 1)
        finally:
            pdf.close()


if __name__ == '__main__':
    ux_harness.main()
