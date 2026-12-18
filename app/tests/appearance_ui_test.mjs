import assert from 'node:assert/strict';
import fs from 'node:fs';
import vm from 'node:vm';

const html = fs.readFileSync(new URL('../../web/index.html', import.meta.url), 'utf8');
const bootstrap = fs.readFileSync(new URL('../../web/appearance.js', import.meta.url), 'utf8');
const setup = fs.readFileSync(new URL('../../web/setup.html', import.meta.url), 'utf8');
const app = fs.readFileSync(new URL('../../web/app.js', import.meta.url), 'utf8');
const css = fs.readFileSync(new URL('../../web/app.css', import.meta.url), 'utf8');
const controller = app.slice(app.indexOf('/* Appearance stays'), app.indexOf('/* ---------------------------------------------------------------- icons'));
const lookOfSrc = app.slice(app.indexOf('function lookOf('), app.indexOf('const ZIMS ='));

const TOKENS = {
  light: { '--ink': '#1d1d1f', '--ink2': '#55555a', '--line2': '#e6e6e9', '--accent': 'rgb(16, 128, 92)', '--font': 'sans-serif', '--display': 'sans-serif' },
  dark: { '--ink': '#f2f2f3', '--ink2': '#c2c2c7', '--line2': '#313134', '--accent': 'rgb(60, 198, 144)', '--font': 'sans-serif', '--display': 'sans-serif' },
};

function makeControl(inTop = false) {
  const attrs = { 'aria-label': inTop ? 'Appearance: System' : 'Appearance' };
  const wrap = inTop ? { title: 'Appearance: System', dataset: { choice: 'system' } } : null;
  return {
    value: '',
    wrap,
    attrs,
    setAttribute(k, v) { attrs[k] = v },
    getAttribute(k) { return attrs[k] },
    closest(sel) { return sel === '.top-appearance' ? wrap : null },
  };
}

function run(saved, dark, blocked = false, withFrame = false, withAppController = true) {
  const controls = [makeControl(false), makeControl(true)];
  const metas = [{ content: '' }, { content: '' }];
  const listeners = { change: [], DOMContentLoaded: [] };
  const notices = [];
  const frameProps = {};
  let reloads = 0;
  const frameStyle = {
    colorScheme: '',
    setProperty(k, v) { frameProps[k] = v },
    removeProperty(k) { delete frameProps[k]; if (k === 'color-scheme') this.colorScheme = '' },
  };
  const frame = withFrame ? {
    src: '/zim/demo.zim/Water',
    contentDocument: { documentElement: { style: frameStyle } },
    contentWindow: { scrollY: 420, location: { reload() { reloads++ } } },
  } : null;
  const media = { matches: dark, addEventListener: (type, fn) => { listeners.os = fn } };
  const htmlEl = { dataset: {} };
  const context = {
    html: htmlEl,
    document: {
      documentElement: htmlEl,
      body: { append() {} },
      createElement: () => ({ style: {}, hidden: false, remove() {} }),
      querySelector: selector => selector === '#wframe' ? frame : null,
      querySelectorAll: selector => selector === '[data-appearance]' ? controls : metas,
      addEventListener: (type, fn) => { (listeners[type] ||= []).push(fn) },
    },
    getComputedStyle: () => {
      const theme = htmlEl.dataset.theme === 'dark' ? 'dark' : 'light';
      const tok = TOKENS[theme];
      return { color: tok['--accent'], getPropertyValue: name => tok[name] || '' };
    },
    localStorage: {
      getItem: () => { if (blocked) throw Error('blocked'); return saved },
      setItem: (k, v) => { if (blocked) throw Error('blocked'); saved = v },
    },
    matchMedia: () => media,
    $: selector => selector === '#wframe' ? frame : null,
    $$: () => controls,
    toast: text => notices.push(text),
  };
  vm.createContext(context);
  vm.runInContext(bootstrap, context);
  const firstPaint = { ...context.document.documentElement.dataset };
  if (withAppController) vm.runInContext(lookOfSrc + '\n' + controller, context);
  const fireChange = value => listeners.change.forEach(fn => fn({ target: { matches: s => s === '[data-appearance]', value } }));
  const fireReady = () => listeners.DOMContentLoaded.forEach(fn => fn());
  return { context, firstPaint, controls, media, metas, listeners, notices, frame, frameProps, frameStyle, reloads: () => reloads, saved: () => saved, fireChange, fireReady };
}

// Explicit saved theme survives OS changes and updates compact mobile label/title/data-choice.
{
  const h = run('light', true);
  assert.equal(h.firstPaint.theme, 'light');
  assert.equal(h.firstPaint.appearance, 'light');
  assert.equal(h.controls[0].value, 'light');
  assert.equal(h.controls[1].value, 'light');
  assert.equal(h.controls[1].getAttribute('aria-label'), 'Appearance: Light');
  assert.equal(h.controls[1].wrap.title, 'Appearance: Light');
  assert.equal(h.controls[1].wrap.dataset.choice, 'light');
  assert.equal(h.controls[0].getAttribute('aria-label'), 'Appearance');
  h.listeners.os();
  assert.equal(h.context.document.documentElement.dataset.theme, 'light');
  assert.equal(h.metas[0].content, '#ffffff');
  h.fireChange('dark');
  assert.equal(h.saved(), 'dark');
  assert.equal(h.controls[0].value, 'dark');
  assert.equal(h.controls[1].value, 'dark');
  assert.equal(h.controls[1].getAttribute('aria-label'), 'Appearance: Dark');
  assert.equal(h.controls[1].wrap.title, 'Appearance: Dark');
  assert.equal(h.controls[1].wrap.dataset.choice, 'dark');
  assert.equal(h.controls[1].getAttribute('data-i18n-aria-label'), 'appearance.current.dark');
  assert.equal(h.controls[1].wrap.dataset.i18nTitle, 'appearance.current.dark');
  assert.equal(h.context.document.documentElement.dataset.theme, 'dark');
  assert.equal(h.metas[0].content, '#1e1e1f');
}

// System follows OS preference changes live.
{
  const h = run('system', false);
  assert.equal(h.firstPaint.theme, 'light');
  assert.equal(h.controls[1].getAttribute('aria-label'), 'Appearance: System');
  assert.equal(h.controls[1].wrap.dataset.choice, 'system');
  h.media.matches = true;
  h.listeners.os();
  assert.equal(h.context.document.documentElement.dataset.theme, 'dark');
  assert.equal(h.controls[1].getAttribute('aria-label'), 'Appearance: System');
}

// Open encyclopedia frame refreshes copied look tokens on both explicit selection and system changes, without reloading or losing scroll position.
{
  const h = run('system', false, false, true);
  h.context.lookOf(h.frame.contentDocument);
  assert.equal(h.frameProps['--lb-ink'], TOKENS.light['--ink']);
  assert.equal(h.frameProps['--lb-link'], TOKENS.light['--accent']);
  assert.equal(h.frameStyle.colorScheme, 'light');
  // Explicit Dark while OS is light: frame updates immediately, scrollY and src stay untouched.
  h.fireChange('dark');
  assert.equal(h.frameProps['--lb-ink'], TOKENS.dark['--ink']);
  assert.equal(h.frameProps['--lb-link'], TOKENS.dark['--accent']);
  assert.equal(h.frameStyle.colorScheme, 'dark');
  assert.equal(h.reloads(), 0);
  assert.equal(h.frame.src, '/zim/demo.zim/Water');
  assert.equal(h.frame.contentWindow.scrollY, 420);
  // OS changes while explicit Dark is active: stays dark.
  h.media.matches = true;
  h.listeners.os();
  assert.equal(h.frameStyle.colorScheme, 'dark');
  // Switch back to System (OS is dark), then OS changes to light: frame refreshes automatically without reload.
  h.fireChange('system');
  assert.equal(h.frameProps['--lb-ink'], TOKENS.dark['--ink']);
  h.media.matches = false;
  h.listeners.os();
  assert.equal(h.frameProps['--lb-ink'], TOKENS.light['--ink']);
  assert.equal(h.frameProps['--lb-link'], TOKENS.light['--accent']);
  assert.equal(h.frameStyle.colorScheme, 'light');
  assert.equal(h.reloads(), 0);
  assert.equal(h.frame.contentWindow.scrollY, 420);
  // Explicit Light while OS is dark: stays light even after OS change.
  h.fireChange('light');
  h.media.matches = true;
  h.listeners.os();
  assert.equal(h.context.document.documentElement.dataset.theme, 'light');
  assert.equal(h.frameProps['--lb-ink'], TOKENS.light['--ink']);
  assert.equal(h.frameStyle.colorScheme, 'light');
}

// Standalone setup.html works without web/app.js via Appearance's own DOMContentLoaded + change wiring.
{
  const h = run('dark', false, false, false, false);
  h.fireReady();
  assert.equal(h.controls[0].value, 'dark');
  h.fireChange('light');
  assert.equal(h.saved(), 'light');
  assert.equal(h.context.document.documentElement.dataset.theme, 'light');
}

// Invalid stored value falls back safely to system.
{
  const h = run('invalid choice', true);
  assert.equal(h.firstPaint.appearance, 'system');
  assert.equal(h.firstPaint.theme, 'dark');
}

// Blocked storage still updates for the visit and surfaces the toast in app.js (and stays silent on setup.html).
{
  const h = run(null, true, true, false, true);
  assert.equal(h.firstPaint.theme, 'dark');
  h.fireChange('light');
  assert.equal(h.context.document.documentElement.dataset.theme, 'light');
  assert.match(h.notices[0], /could not save/);

  const setupBlocked = run(null, true, true, false, false);
  setupBlocked.fireChange('light');
  assert.equal(setupBlocked.context.document.documentElement.dataset.theme, 'light');
}

// Missing appearance.js bootstrap does not crash app.js; CSS prefers-color-scheme fallback takes over cleanly.
{
  const ctx = { document: { querySelector: () => null }, $: () => null, toast() {} };
  vm.createContext(ctx);
  assert.doesNotThrow(() => vm.runInContext(controller + '\nappearanceControls();', ctx));
}

// Dark-mode semantic colour cascade, no-JS dark-system fallback, custom chevron, and mobile compact icon+chevron styling in app.css.
assert.equal(css.includes(':root[data-theme="dark"]'), false, 'dark tokens must not outweigh .plat-mac');
assert(css.includes('[data-theme="light"]{color-scheme:light}'), 'explicit light pins color-scheme:light on dark OS');
const sysDarkAt = css.indexOf('@media (prefers-color-scheme:dark){:root:where(:not([data-theme="light"])){');
assert(sysDarkAt > css.indexOf('\n[data-theme="dark"]{'), 'no-JS dark fallback follows explicit dark tokens');
assert(sysDarkAt < css.indexOf('@supports (color:-apple-system-label){.plat-mac{'), 'Mac semantic tokens follow no-JS dark fallback');
assert(css.indexOf('\n[data-theme="dark"]{') < css.indexOf('html.plat-win{'), 'Windows tokens follow dark defaults');
assert(css.indexOf('html.plat-win{') < css.indexOf('html.plat-win[data-theme="dark"]{'), 'Windows dark tokens follow Windows light');
assert(css.indexOf('html.plat-win[data-theme="dark"]{') < css.indexOf('@media (prefers-color-scheme:dark){html.plat-win:where(:not([data-theme="light"])){'), 'Windows no-JS dark fallback follows Windows dark tokens');
assert.match(css, /label\.appearance\{/, 'label.appearance styles desktop and setup controls');
assert.match(css, /@media \(forced-colors:none\)\{[\s\S]*label\.appearance::after/, 'custom chevron preserves forced-colors fallback');
assert.match(css, /@media \(max-width:639px\) and \(forced-colors:active\)\{[\s\S]*\.top-appearance/, 'mobile icon trigger preserves forced-colors visibility');
assert.match(css, /\.top-appearance:has\(select:focus-visible\)/, 'mobile icon trigger renders focus ring');

// Entry points load appearance.js before app.css and render <optgroup label="Appearance"> in every control.
for (const [entry, markup] of [['library', html], ['setup', setup], ['manage', setup]]) {
  assert(markup.indexOf('/ui/appearance.js') >= 0, entry + ' loads appearance');
  assert(markup.indexOf('/ui/appearance.js') < markup.indexOf('/ui/app.css'), entry + ' resolves before CSS');
  assert.match(markup, /<select data-appearance[^>]*><optgroup label="Appearance" data-i18n-label="appearance.label"[^>]*>/, entry + ' wraps options in a translatable Appearance optgroup');
  for (const [mode, name] of [['system', 'System'], ['light', 'Light'], ['dark', 'Dark']]) {
    assert.ok(markup.includes(`<option value="${mode}" data-i18n="appearance.${mode}">${name}</option>`));
  }
  for (const [saved, systemDark, expected] of [[null, true, 'dark'], [null, false, 'light'], ['light', true, 'light'], ['dark', false, 'dark']]) {
    assert.equal(run(saved, systemDark).firstPaint.theme, expected, entry + ' applies saved/system choice');
  }
}

// Offline shell caches appearance.js.
const sw = fs.readFileSync(new URL('../../web/sw.js', import.meta.url), 'utf8');
assert.match(sw, /FILES = \[[^\n]*'\/ui\/appearance.js'/, 'offline shell caches initializer');

// Phone compact icon+chevron control lives in the shared banner with all three state icons and optgroup.
assert.match(html, /<header[\s\S]*class="top-appearance"[\s\S]*app-ico-system[\s\S]*app-ico-light[\s\S]*app-ico-dark[\s\S]*app-chev[\s\S]*<select data-appearance aria-label="Appearance: System"[^>]*><optgroup label="Appearance"[^>]*>[\s\S]*<\/header>/);

console.log('Appearance passed (first paint, persistence, OS changes, live iframe sync, compact mobile icons/optgroup, setup control, semantic cascade, chevron, invalid/blocked storage).');
