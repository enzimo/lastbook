"""Browser checks of the Videos pages (#/videos) and the watch page (#/watch/<id>) over the small real library.

Run with the optional Playwright development tool and a Chrome or Chromium:
    python3 -B app/tests/videos_browser.py [--chromium /path/to/chromium]
"""
import json
import shutil

import ux_harness
from playwright.sync_api import expect

# More videos than one page of a list (48), so "Show more videos" appears: copies of the clip, never links.
EXTRA = 60
_lib = ux_harness.DATA / 'library-data'
_recs = json.loads((_lib / 'catalog.json').read_text(encoding='utf-8'))
for _n in range(1, EXTRA + 1):
    _path = f'videos/extra-{_n}.webm'
    shutil.copyfile(ux_harness.CLIP, _lib / _path)
    _recs.append({'id': f'extra-{_n}', 'kind': 'video', 'title': f'Extra video {_n:02d}: water basics', 'publisher': 'Test channel',
                  'collection': 'Test videos', 'category': 'first-aid', 'path': _path, 'bytes': ux_harness.CLIP.stat().st_size,
                  'duration': 150})
(_lib / 'catalog.json').write_text(json.dumps(_recs), encoding='utf-8')

STOPPED = lambda t, **more: {'t': t, 'd': 150, 'title': 'Test video', 'at': 1, **more}


class Videos(ux_harness.LibraryTest):
    def watching(self, vid='video-1', storage=None, **kw):
        page = self.open('#/watch/' + vid, storage=storage, wait='h1.vtitle', **kw)
        page.wait_for_selector('#cues .cue')
        page.evaluate('() => { document.querySelector("#vid").muted = true }')
        return page

    def test_play_on_the_player_resumes_where_the_person_stopped(self):
        page = self.watching(storage={'sg.vprog': {'video-1': STOPPED(81)}})
        expect(page.locator('#resume')).to_be_visible()
        page.click('#vid')   # the player's own control: a click on the picture plays it
        page.wait_for_function('() => !document.querySelector("#vid").paused')
        page.wait_for_function('() => document.querySelector("#vid").currentTime > 80', timeout=3000)
        expect(page.locator('#resume')).to_have_count(0)
        page.evaluate('() => document.querySelector("#vid").pause()')
        self.assertGreater(page.evaluate('() => JSON.parse(localStorage.getItem("sg.vprog"))["video-1"].t'), 80)
        # "Start over" still starts at the beginning
        page = self.watching(storage={'sg.vprog': {'video-1': STOPPED(81)}})
        page.click('#resNo')
        page.wait_for_function('() => !document.querySelector("#vid").paused && document.querySelector("#vid").currentTime > 0.5')
        self.assertLess(page.evaluate('() => document.querySelector("#vid").currentTime'), 10)
        # a place picked on the player answers the offer too, even in the first second: Play then plays from there
        page = self.watching(storage={'sg.vprog': {'video-1': STOPPED(81)}})
        page.wait_for_function('() => document.querySelector("#vid").readyState >= 1')   # a seek on the player's bar: the video has its length
        page.evaluate('() => { document.querySelector("#vid").currentTime = 0.5 }')
        expect(page.locator('#resume')).to_have_count(0)
        page.click('#vid')
        page.wait_for_function('() => !document.querySelector("#vid").paused')
        page.wait_for_timeout(500)
        self.assertLess(page.evaluate('() => document.querySelector("#vid").currentTime'), 10)

    def test_a_transcript_line_picked_before_the_video_has_loaded_plays_from_there(self):
        page = self.open('#/videos', storage={'sg.vprog': {'video-1': STOPPED(81)}})
        self.delay(page, '**/*.webm', 2)   # the file comes slowly: the player doesn't know its length yet
        page.evaluate('location.hash = "#/watch/video-1"')
        page.wait_for_selector('#cues .cue')
        page.evaluate('() => { document.querySelector("#vid").muted = true }')
        expect(page.locator('#resume')).to_be_visible()
        self.assertEqual(page.evaluate('() => document.querySelector("#vid").readyState'), 0)
        page.locator('#cues .cue').first.click()   # 0:00
        page.wait_for_function('() => !document.querySelector("#vid").paused && document.querySelector("#vid").readyState >= 1', timeout=8000)
        page.wait_for_timeout(800)
        self.assertLess(page.evaluate('() => document.querySelector("#vid").currentTime'), 10)
        expect(page.locator('#resume')).to_have_count(0)

    def test_a_saved_moment_picked_while_resume_is_offered_plays_from_the_moment(self):
        moment = {'kind': 'video-moment', 'videoId': 'video-1', 'time': 0, 'videoTitle': 'Test video 1', 'title': 'Start',
                  'key': 'm:video-1:0'}
        page = self.watching(storage={'sg.vprog': {'video-1': STOPPED(81)}, 'sg.saved': [moment]})
        page.wait_for_function('() => document.querySelector("#vid").readyState >= 1')   # a moment plays once the player is ready
        expect(page.locator('#resume')).to_be_visible()
        # the offer must be gone before Play is called: WebKit can deliver play before seeking, and play takes a showing offer
        self.assertFalse(page.evaluate('() => { document.querySelector("[data-moment-play=\'0\']").click(); return !!document.getElementById("resume") }'))
        page.wait_for_function('() => !document.querySelector("#vid").paused && document.querySelector("#vid").currentTime > 0.5')
        self.assertLess(page.evaluate('() => document.querySelector("#vid").currentTime'), 10)

    def test_a_continue_watching_card_opens_with_its_resume_offer(self):
        stopped = {'video-2': STOPPED(12), 'video-3': STOPPED(133), 'video-4': STOPPED(81)}
        page = self.open('#/videos', storage={'sg.vprog': stopped})
        page.wait_for_selector('#vrows .rail')
        cards = set(page.eval_on_selector_all('#vrows .vcard', 'cs => cs.filter(c => /^Resume at/.test(c.querySelector(".vm").textContent))'
                                                              '.map(c => decodeURIComponent(c.getAttribute("href").split("?")[0].slice(8)))'))
        offers = set()
        for vid in stopped:
            if self.watching(vid, storage={'sg.vprog': stopped}).locator('#resume').count():
                offers.add(vid)
        self.assertIn('video-4', offers)
        self.assertEqual(cards, offers)

    def test_the_transcript_follows_the_video_without_scrolling_the_page(self):
        page = self.watching(width=1280, height=800)
        # a long note under the video, so the transcript panel can leave the screen
        page.evaluate('() => { document.querySelector("#morev").style.minHeight = "2000px" }')
        page.evaluate('() => { const v = document.querySelector("#vid"); v.currentTime = 40; v.play() }')
        page.wait_for_function('() => +document.querySelector(".cue.on")?.dataset.t >= 40')
        page.mouse.move(300, 400)
        page.mouse.wheel(0, 1600)
        page.wait_for_function('() => scrollY > 1000')
        page.wait_for_timeout(300)   # let the wheel scroll settle
        self.assertLess(page.evaluate('() => document.querySelector("#tx").getBoundingClientRect().bottom'), 0)
        y = page.evaluate('() => scrollY')
        t = page.evaluate('() => +document.querySelector(".cue.on").dataset.t')
        page.wait_for_function(f'() => +document.querySelector(".cue.on").dataset.t >= {t + 3}', timeout=8000)
        self.assertEqual(page.evaluate('() => scrollY'), y)
        inside = page.evaluate('''() => { const b = document.querySelector("#cues"), c = document.querySelector(".cue.on");
            return c.offsetTop - b.firstElementChild.offsetTop >= b.scrollTop - 1
              && c.offsetTop - b.firstElementChild.offsetTop + c.offsetHeight <= b.scrollTop + b.clientHeight + 1 }''')
        self.assertTrue(inside, 'the active caption is in view in the transcript box')
        self.assertGreater(page.evaluate('() => document.querySelector("#cues").scrollTop'), 0)

    def test_typing_in_the_transcript_search_rebuilds_the_list_once(self):
        page = self.watching()
        page.evaluate('''() => { window.rebuilds = 0;
            new MutationObserver(() => { window.rebuilds++ }).observe(document.querySelector("#cues"), { childList: true }) }''')
        page.click('#cueQ')
        page.keyboard.type('caption 12', delay=60)
        page.wait_for_timeout(1000)   # the filter waits for a pause in typing
        self.assertLessEqual(page.evaluate('rebuilds'), 2)
        cues = page.evaluate('() => fetch("/api/transcript/video-1").then(r => r.json()).then(d => d.cues)')
        want = [c['text'] for c in cues if 'caption 12' in c['text'].lower()]
        self.assertTrue(want)
        expect(page.locator('#cues .cue span')).to_have_text(want)
        expect(page.locator('#cues .cue mark').first).to_have_text('Caption 12')

    def test_show_more_videos_keeps_the_keyboard_in_the_list(self):
        page = self.open('#/videos/all', wait='#vmb')
        expect(page.locator('#vg .vcard')).to_have_count(48)
        page.focus('#vmb')
        page.keyboard.press('Enter')
        expect(page.locator('#vg .vcard')).to_have_count(8 + EXTRA)
        self.assertTrue(page.evaluate('() => document.activeElement === document.querySelectorAll("#vg .vcard")[48]'))

    def test_the_videos_search_finds_a_plural(self):
        page = self.open('#/videos')
        page.fill('#vq', 'tourniquets')
        page.press('#vq', 'Enter')
        page.wait_for_selector('#vg .vcard, #vg .empty')
        expect(page.locator('#vg .vcard')).to_have_count(1)
        expect(page.locator('#vg .vcard b')).to_have_text('Test video 1: tourniquet basics')


if __name__ == '__main__':
    ux_harness.main()
