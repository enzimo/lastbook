"""The offline map in a real browser.

The test library has no map data; where a map response matters it is stubbed with page.route.
    python3 -B app/tests/map_browser.py [--chromium /path/to/chromium]
"""
import json
import re
from urllib.parse import parse_qs

import ux_harness
from playwright.sync_api import expect

# A base-only download, as server.map_info describes one: no pins and no box of its own
BASE_ONLY = {'aerial': False, 'layers': [], 'bounds': None, 'detail': False, 'contours': False, 'meta': {},
             'datasets': [{'label': 'Main roads, towns and water for the whole US (OpenStreetMap, USGS)', 'status': 'Shown at every zoom level'}],
             'national': {'state': 'complete', 'stage': 'ready', 'features': 1}, 'version': 'n1',
             'aerial_detail': None, 'aerial_rev': None, 'terrain_circle': None}
# A map of somewhere else, as a region build (tools/build_region_de_be.py) describes one: only its own area is drawn
BERLIN = {**BASE_ONLY, 'layers': ['hospital'], 'bounds': [13.084, 52.34, 13.762, 52.662], 'detail': True, 'meta': {'region': 'DE-BE'}, 'version': 'mDE-BEn0'}
OUTSIDE = 'Outside the area this map covers'


def view(page):
    """The map's place from the address bar, once it has written one."""
    page.wait_for_function("/[?&]z=/.test(location.hash)")
    q = parse_qs(page.evaluate('location.hash').split('?', 1)[1])
    return float(q['lat'][0]), float(q['lon'][0]), float(q['z'][0])


class Map(ux_harness.LibraryTest):
    def test_phone_tab_bar_does_not_cover_the_map(self):
        for w, h in ((360, 740), (390, 844)):
            page = self.open('#/map', width=w, height=h, phone=True, wait='#mapwrap')
            gap = page.evaluate("document.querySelector('.tabbar').getBoundingClientRect().top - document.getElementById('mapwrap').getBoundingClientRect().bottom")
            self.assertGreaterEqual(gap, 0, f'{w}x{h}: the tab bar covers the bottom {-gap:.0f} px of the map')
        for w in (800, 1280):   # no tab bar there: no room kept for it
            page = self.open('#/map', width=w, height=850, wait='#mapwrap')
            bottom = page.evaluate("document.getElementById('mapwrap').getBoundingClientRect().bottom")
            self.assertGreater(bottom, 850 - 70, f'{w} wide: the map ends {850 - bottom:.0f} px above the window bottom')

    def test_map_opens_where_you_left_it(self):
        page = self.open('#/map', wait='#mapwrap')
        self.assertLess(view(page)[2], 6, 'a new profile opens the whole map')
        page = self.open('#/map?lat=39.74&lon=-104.99&z=13', wait='#mapwrap')
        page.wait_for_function("location.hash.includes('lon=-104.99000')")
        page.click('.side a[data-nav=videos]')
        page.wait_for_selector('#mapwrap', state='detached')
        page.click('.side a[data-nav=map]')
        page.wait_for_selector('#mapwrap')
        lat, lon, z = view(page)
        self.assertEqual(z, 13)
        self.assertAlmostEqual(lat, 39.74, delta=0.01)
        self.assertAlmostEqual(lon, -104.99, delta=0.01)


    def test_map_link_on_the_map_then_escape_closes_only_layers(self):
        page = self.open('#/map', wait='#mapwrap')
        view(page)
        page.evaluate("document.getElementById('mapwrap').dataset.old = '1'")
        page.click('.side a[data-nav=map]')
        page.wait_for_selector('#mapwrap:not([data-old])')
        view(page)
        page.evaluate("document.getElementById('mapwrap').classList.add('max')")   # full screen where the browser has no Fullscreen API
        page.click('#layers-btn')
        expect(page.locator('#layers')).to_be_visible()
        page.keyboard.press('Escape')
        expect(page.locator('#layers')).to_be_hidden()
        expect(page.locator('#mapwrap')).to_have_class(re.compile(r'\bmax\b'))


    def base_only(self, route, info=BASE_ONLY):
        """A page showing `route` from a base-only download (or the map `info` describes), whose tiles hold nothing."""
        page = self.open()
        page.route('**/api/map/info', lambda r: r.fulfill(content_type='application/json', body=json.dumps(info)))
        page.route('**/api/map/tile/**', lambda r: r.fulfill(content_type='application/json', body='{"z":8,"layers":{}}'))
        page.evaluate('r => { location.hash = r }', route)
        expect(page.locator('#mdata')).to_contain_text('Main roads')
        return page

    def test_outside_the_us_a_base_map_says_it_has_nothing_there(self):
        page = self.base_only('#/map?lat=55.68&lon=12.57&z=8')   # Copenhagen
        expect(page.locator('#mstatus')).to_contain_text(OUTSIDE)
        page.evaluate("document.getElementById('mapwrap').dataset.old = '1'; location.hash = '#/map?lat=61.2&lon=-149.9&z=8'")   # Anchorage; the US outlines are loaded now
        page.wait_for_selector('#mapwrap:not([data-old])')
        expect(page.locator('#mdata')).to_contain_text('Main roads')
        expect(page.locator('#mstatus')).not_to_contain_text(OUTSIDE)

    def test_the_first_tiles_ask_for_the_map_the_info_names(self):
        """After a switch of maps and a reload, tiles cached for the previous map must not be reused: each asks by version."""
        page = self.open()
        asked = []
        page.on('request', lambda r: ('/api/map/tile/' in r.url or '/api/map/crops/' in r.url) and asked.append(r.url))
        def slow_info(route):   # the map info comes a second after the page has started drawing
            page.wait_for_timeout(1000)
            route.fulfill(content_type='application/json', body=json.dumps(BASE_ONLY))
        page.route('**/api/map/info', slow_info)
        self.addCleanup(page.unroute_all, behavior='ignoreErrors')
        page.route('**/api/map/tile/**', lambda r: r.fulfill(content_type='application/json', body='{"z":8,"layers":{}}'))
        page.route('**/api/map/crops/**', lambda r: r.fulfill(status=204))
        page.evaluate('location.hash = "#/map?lat=39.74&lon=-104.99&z=8"')
        expect(page.locator('#mdata')).to_contain_text('Main roads')
        page.wait_for_timeout(500)
        self.assertTrue([u for u in asked if '/api/map/tile/' in u] and [u for u in asked if '/api/map/crops/' in u], asked)
        self.assertEqual([u for u in asked if '?v=n1' not in u], [])

    def test_the_map_draws_when_its_details_stall_and_asks_again_by_version(self):
        page = self.open()
        events, terrain = [], []
        page.on('request', lambda r: '/api/map/tile/' in r.url and events.append(r.url))
        page.on('request', lambda r: '/api/map/terrain/' in r.url and terrain.append(r.url))
        page.route('**/api/map/terrain/**', lambda r: r.fulfill(status=404))   # no relief here: a miss is cached
        def stalled_info(route):   # longer than the map waits for its details
            page.wait_for_timeout(4000)
            events.append('details')
            route.fulfill(content_type='application/json', body=json.dumps(BASE_ONLY))
        page.route('**/api/map/info', stalled_info)
        self.addCleanup(page.unroute_all, behavior='ignoreErrors')
        page.route('**/api/map/tile/**', lambda r: r.fulfill(content_type='application/json', body='{"z":8,"layers":{}}'))
        page.evaluate('location.hash = "#/map?lat=39.74&lon=-104.99&z=8"')
        expect(page.locator('#mdata')).to_contain_text('Main roads', timeout=10000)
        page.wait_for_timeout(500)
        before, after = events[:events.index('details')], events[events.index('details') + 1:]
        self.assertTrue(before, 'no tiles while the details stalled')
        self.assertTrue(after and all('?v=n1' in u for u in after), after)
        key = lambda u: u.split('/api/map/tile/')[1].split('?')[0]
        self.assertTrue({key(u) for u in before} & {key(u) for u in after}, 'a tile drawn during the stall is asked for again by version')
        self.assertTrue([u for u in terrain if '?v=' not in u], 'no relief asked for while the details stalled')
        self.assertTrue([u for u in terrain if '?v=n1' in u], 'relief missed during the stall is not asked for again by version')

    def test_the_us_shown_while_map_details_fail_is_not_kept_as_the_place(self):
        page = self.open()
        answers = iter([dict(status=503, body='{}')])   # the first open: no map details; then Berlin's
        page.route('**/api/map/info', lambda r: r.fulfill(content_type='application/json', **next(answers, dict(body=json.dumps(BERLIN)))))
        page.route('**/api/map/tile/**', lambda r: r.fulfill(content_type='application/json', body='{"z":8,"layers":{}}'))
        page.evaluate('location.hash = "#/map"')
        expect(page.locator('#mdata')).to_contain_text('Map details unavailable')
        page.wait_for_timeout(300)
        self.assertEqual(page.evaluate('location.hash'), '#/map')   # the whole US stands in, and the address names no place to reload into
        page.evaluate('location.hash = "#/guides"')
        page.wait_for_selector('main h1')
        page.evaluate('location.hash = "#/map"')
        expect(page.locator('#mdata')).to_contain_text('Main roads')
        page.wait_for_function('/[?&]lon=1[34]\\./.test(location.hash)')   # the whole of Berlin's map, as on a first visit
        lat, lon, _ = view(page)
        self.assertAlmostEqual(lat, 52.5, delta=0.3)

    def test_a_map_of_somewhere_else_says_it_has_nothing_in_the_us(self):
        page = self.base_only('#/map?lat=39.74&lon=-104.99&z=8', BERLIN)   # Denver, with Berlin's map active
        expect(page.locator('#mstatus')).to_contain_text(OUTSIDE)


if __name__ == '__main__':
    ux_harness.main()
