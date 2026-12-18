"""Chat in a real browser: the answer as it is written, stopped, cut off, or replaced by matching pages.

The test library has no model. Where a test needs one, the server's assistant is swapped for a stand-in that streams the
same events assistant.chat sends (found, sources, state, tool, delta, done, error), slowly, so the page sees a real stream.

    python3 -B app/tests/chat_browser.py [--chromium /path/to/chromium]
"""
import json
import os
import socket
import struct
import time
import unittest
from unittest import mock


import ux_harness
from playwright.sync_api import expect

server = ux_harness.server
ONLINE = {'model': 'test-model', 'online': True, 'error': None, 'local': None, 'vision': False, 'index': {'state': 'off'}}
SOURCES = [
    {'key': 'S1', 'doc_id': 'manual', 'title': 'Field first aid manual', 'publisher': 'Test publisher', 'kind': 'pdf',
     'pages': 12, 'page': 3, 't': None, 'excerpt': 'Boil water for one minute to make it safe to drink.'},
    {'key': 'S2', 'doc_id': 'manual', 'title': 'Field first aid manual', 'publisher': 'Test publisher', 'kind': 'pdf',
     'pages': 12, 'page': 4, 't': None, 'excerpt': 'Let the water cool in a clean, covered pot.'},
]
QUESTION = 'How do I make water safe to drink?'


def model(lines=12, pause=0.1, end='done'):
    """A stand-in for assistant.chat. end: done, unavailable (the model is gone before it writes), internal (an error
    after some of the answer), reset (the connection drops after some of the answer)."""
    def chat(messages, about, emit, cancelled):
        emit({'type': 'found', 'count': 2})
        emit({'type': 'sources', 'sources': SOURCES})
        emit({'type': 'state', 'state': 'thinking'})
        time.sleep(pause)
        if end == 'unavailable':
            emit({'type': 'error', 'error': 'model_unavailable', 'text': 'The local model stopped responding.'})
            return
        emit({'type': 'tool', 'name': 'search_library', 'args': {'query': 'boil water'}, 'phase': 'start'})
        emit({'type': 'tool', 'name': 'search_library', 'args': {'query': 'boil water'}, 'phase': 'done', 'summary': {'count': 2}})
        emit({'type': 'state', 'state': 'writing'})
        answer = ''
        for n in range(lines):
            if cancelled():
                return
            piece = f'Step {n + 1}: bring the water to a rolling boil for one minute [S{n % 2 + 1}].\n\n'
            answer += piece
            emit({'type': 'delta', 'text': piece})
            time.sleep(pause)
        if end == 'internal':
            emit({'type': 'error', 'error': 'internal', 'text': 'The assistant stopped on an internal error (KeyError).'})
        elif end == 'reset':   # drop the connection at once, as a crash or a lost network would
            handler = next(c.cell_contents for c in emit.__closure__ if isinstance(c.cell_contents, server.Handler))
            handler.connection.setsockopt(socket.SOL_SOCKET, socket.SO_LINGER, struct.pack('ii', 1, 0))
            os.close(handler.connection.detach())
        else:
            emit({'type': 'done', 'answer': answer, 'sources': SOURCES, 'consulted': [], 'invalid': [], 'tools': [],
                  'latency': {'first_token_s': 0.1, 'total_s': 1.0}})
    return chat


class Chat(ux_harness.LibraryTest):
    def online(self, **kw):
        self.enterContext(mock.patch.object(server.assistant, 'model_status', return_value=ONLINE))
        self.enterContext(mock.patch.object(server.assistant, 'chat', model(**kw)))

    def ask(self, question=QUESTION, **kw):
        page = self.open('#/ask', wait='#chatIn', **kw)
        page.fill('#chatIn', question)
        page.press('#chatIn', 'Enter')
        return page

    def bot(self, page):
        return page.locator('.msg.bot').last

    # 1. Enter while an answer is written
    def test_enter_twice_does_not_stop_the_answer(self):
        self.online()
        page = self.ask()
        page.press('#chatIn', 'Enter')
        expect(self.bot(page).locator('.ans-actions')).to_be_visible()
        expect(self.bot(page).locator('.answer')).to_contain_text('Step 12')
        expect(self.bot(page)).not_to_contain_text('Stopped.')

    def test_enter_on_a_follow_up_does_not_cut_the_answer_off(self):
        self.online()
        page = self.ask()
        expect(self.bot(page).locator('.answer')).to_contain_text('Step 1')
        page.fill('#chatIn', 'And for how long?')
        page.press('#chatIn', 'Enter')
        expect(self.bot(page).locator('.ans-actions')).to_be_visible()
        expect(self.bot(page).locator('.answer')).to_contain_text('Step 12')
        expect(self.bot(page)).not_to_contain_text('Stopped.')
        expect(page.locator('#chatIn')).to_have_value('And for how long?')   # still there to send

    def test_stop_button_still_stops(self):
        self.online(lines=60)
        page = self.ask()
        expect(self.bot(page).locator('.answer')).to_contain_text('Step 1')
        page.click('#sendBtn')
        expect(self.bot(page)).to_contain_text('(Stopped.)')
        expect(page.locator('#sendBtn')).to_have_attribute('aria-label', 'Send')

    def test_escape_still_stops(self):
        self.online(lines=60)
        page = self.ask()
        expect(self.bot(page).locator('.answer')).to_contain_text('Step 1')
        page.press('#chatIn', 'Escape')
        expect(self.bot(page)).to_contain_text('(Stopped.)')

    # 2. The model fails: the matching pages are shown when the answer ends, and kept
    def test_model_failure_shows_and_keeps_matching_pages(self):
        self.online(end='unavailable')
        page = self.open('#/ask', wait='#chatIn')
        self.delay(page, '**/api/retrieve*', 1)
        self.addCleanup(page.unroute_all, behavior='ignoreErrors')
        page.fill('#chatIn', QUESTION)
        page.press('#chatIn', 'Enter')
        expect(self.bot(page).locator('.ans-error')).to_contain_text('Here are the pages that best match your question')
        expect(page.locator('#sendBtn')).to_have_attribute('aria-label', 'Send')   # the answer has ended
        self.assertGreaterEqual(self.bot(page).locator(':scope > .srccards a.srccard').count(), 1)
        saved = page.evaluate("JSON.parse(localStorage.getItem('sg.chats'))[0].messages[1]")
        self.assertGreaterEqual(len(saved.get('fallback') or []), 1)

    # 3. Coming back to a chat while its answer is written
    def test_returning_mid_answer_shows_stop(self):
        self.online(lines=30)
        page = self.ask()
        expect(self.bot(page).locator('.answer')).to_contain_text('Step 1')
        chat = page.evaluate('location.hash')
        page.evaluate("location.hash = '#/guides'")
        expect(page.locator('#chatIn')).to_have_count(0)
        page.evaluate(f'location.hash = {json.dumps(chat)}')
        expect(page.locator('#sendBtn')).to_have_attribute('aria-label', 'Stop the answer')
        expect(page.locator('#sendBtn')).to_have_class('sendbtn stop')
        expect(self.bot(page).locator('.ans-actions')).to_be_visible()
        expect(page.locator('#sendBtn')).to_have_attribute('aria-label', 'Send')

    # 4. An answer cut off by an error keeps its sources
    def assert_citations_have_sources(self, page):
        bot = self.bot(page)
        expect(bot.locator('.ans-actions')).to_be_visible()
        expect(bot.locator('h3.srch')).to_have_text('Sources (2)')
        keys = bot.locator('a.cite').evaluate_all('as => as.map(a => a.dataset.key)')
        self.assertTrue(keys)
        for k in set(keys):
            expect(bot.locator(f'#src-{k}')).to_have_count(1)
        expect(bot).not_to_contain_text('Stopped.')

    def test_answer_cut_off_by_an_error_keeps_its_sources(self):
        self.online(lines=4, end='internal')
        page = self.ask()
        self.assert_citations_have_sources(page)
        expect(self.bot(page).locator('.ans-error')).to_contain_text('internal error')

    def test_lost_connection_is_said_plainly(self):
        self.online(lines=4, end='reset')
        page = self.ask()
        self.assert_citations_have_sources(page)
        expect(self.bot(page).locator('.ans-error')).to_have_text('The connection was lost before the answer finished.')

    # 5. A very long question with no model still gets matching pages
    def test_long_question_without_a_model_shows_pages(self):
        page = self.ask('water ' * 20000)
        expect(self.bot(page).locator(':scope > .srccards a.srccard').first).to_be_visible()

    def test_failed_search_without_a_model_says_so(self):
        page = self.open('#/ask', wait='#chatIn')
        page.route('**/api/retrieve*', lambda route: route.abort())
        page.fill('#chatIn', QUESTION)
        page.press('#chatIn', 'Enter')
        expect(self.bot(page).locator('.ans-error')).to_contain_text('The library search did not work either.')

    # 6. The Chats panel on a narrow window
    def test_chats_panel_takes_focus_and_escape_closes_it(self):
        page = self.open('#/ask', width=800, height=800, wait='#chatIn')
        expect(page.locator('#chatIn')).to_be_focused()   # the page's own first focus comes just after it opens
        page.click('#openSide')
        expect(page.locator('#chatSide')).to_have_class('chat-side open')
        self.assertTrue(page.evaluate("!!document.activeElement.closest('#chatSide')"))
        self.assertTrue(page.evaluate("document.querySelector('.chat-main').inert"))
        page.keyboard.press('Escape')
        expect(page.locator('#chatSide')).to_have_class('chat-side')
        expect(page.locator('#openSide')).to_be_focused()
        self.assertFalse(page.evaluate("document.querySelector('.chat-main').inert"))
        page.click('#openSide')
        page.click('#closeSide')
        expect(page.locator('#openSide')).to_be_focused()

    def assert_chat_open_to_typing(self, page):
        expect(page.locator('#chatSide')).to_have_class('chat-side')
        self.assertFalse(page.evaluate("document.querySelector('.chat-main').inert"))
        expect(page.locator('#chatIn')).to_be_focused()
        page.keyboard.type('boil water')
        expect(page.locator('#chatIn')).to_have_value('boil water')

    def test_new_chat_in_the_panel_closes_it_on_the_new_chat_screen(self):
        page = self.open('#/ask', width=390, height=844, wait='#chatIn')
        page.click('#openSide')
        expect(page.locator('#chatSide')).to_have_class('chat-side open')
        page.click('#newChat2')   # the address is #/ask already: the page is not opened again
        self.assert_chat_open_to_typing(page)

    def test_widening_the_window_closes_the_panel(self):
        page = self.open('#/ask', width=390, height=844, wait='#chatIn')
        page.click('#openSide')
        expect(page.locator('#chatSide')).to_have_class('chat-side open')
        page.set_viewport_size({'width': 1280, 'height': 844})   # the chats are a column beside the chat at this width
        self.assert_chat_open_to_typing(page)
        expect(page.locator('#chatSide')).to_be_visible()

    # 7. The view follows the end of the answer, not the end of the page, and stops when the reader scrolls away
    def ends(self, page):
        """Where the last answer ends, where the question box starts, and how far the page is scrolled."""
        return page.evaluate("""() => {
            const a = [...document.querySelectorAll('.msg.bot')].pop().querySelector('.answer');
            return { top: a.getBoundingClientRect().top, end: a.getBoundingClientRect().bottom,
                     box: document.querySelector('.composer').getBoundingClientRect().top, y: scrollY };
        }""")

    def finished(self, page):
        expect(self.bot(page).locator('.ans-actions')).to_be_visible()
        page.wait_for_timeout(200)   # a last redraw, if one was still waiting
        return self.ends(page)

    def test_short_answer_stays_in_view_when_it_finishes(self):
        self.online(lines=4)
        page = self.ask(height=560)
        at = self.finished(page)
        self.assertGreaterEqual(at['top'], 0)   # the whole answer is on the screen, the sources below it
        self.assertLessEqual(at['end'], at['box'])
        self.assertGreater(page.evaluate('document.body.scrollHeight - innerHeight - scrollY'), 100)

    def test_long_answer_keeps_its_end_above_the_question_box(self):
        self.online(lines=40, pause=0.03)
        page = self.ask(height=700)
        expect(self.bot(page).locator('.answer')).to_contain_text('Step 20')
        at = self.ends(page)
        self.assertLess(abs(at['box'] - at['end']), 60)   # while it is written
        at = self.finished(page)
        self.assertLess(abs(at['box'] - at['end']), 60)   # and when it is done

    def scrolled_up_and_kept(self, move):
        self.online(lines=40, pause=0.05)
        page = self.ask(height=700)
        expect(self.bot(page).locator('.answer')).to_contain_text('Step 15')
        move(page)
        y = page.evaluate('scrollY')
        expect(self.bot(page).locator('.answer')).to_contain_text('Step 30')   # many redraws later
        self.assertLessEqual(page.evaluate('scrollY'), y)
        self.assertLessEqual(self.finished(page)['y'], y)

    def test_wheel_up_is_not_pulled_back(self):
        self.scrolled_up_and_kept(lambda page: (page.mouse.move(640, 300), page.mouse.wheel(0, -300)))

    def test_wheel_up_stops_following_before_the_page_moves(self):
        # the wheel event comes before the page scrolls: a redraw in between must not pull the view down
        self.scrolled_up_and_kept(lambda page: page.evaluate("dispatchEvent(new WheelEvent('wheel', { deltaY: -100 }))"))

    def test_scrollbar_drag_is_not_pulled_back(self):
        # a scrollbar drag sends no wheel or key event, only moves the page (headless Chromium draws no scrollbar to drag)
        self.scrolled_up_and_kept(lambda page: page.evaluate('scrollBy(0, -300)'))

    def test_scrolling_back_down_to_the_end_follows_again(self):
        self.online(lines=60, pause=0.05)
        page = self.ask(height=700)
        expect(self.bot(page).locator('.answer')).to_contain_text('Step 10')
        page.mouse.move(640, 300)
        page.mouse.wheel(0, -300)
        page.wait_for_timeout(300)
        page.evaluate("(() => { const a = [...document.querySelectorAll('.msg.bot')].pop().querySelector('.answer'), "
                      "b = document.querySelector('.composer').getBoundingClientRect().top; "
                      "scrollBy(0, a.getBoundingClientRect().bottom - b) })()")
        at = self.finished(page)
        self.assertLess(abs(at['box'] - at['end']), 60)


if __name__ == '__main__':
    ux_harness.main()
