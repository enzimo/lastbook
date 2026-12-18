'use strict';
/* Shared by the library and setup/manage pages; runs before CSS to avoid a theme flash. */
const Appearance = (() => {
  const system = matchMedia('(prefers-color-scheme: dark)');
  const LABELS = { system: 'System', light: 'Light', dark: 'Dark' };
  const valid = choice => Object.prototype.hasOwnProperty.call(LABELS, choice);
  const listeners = new Set();
  let onSaveError = null;
  function labelOf(choice) {
    return 'Appearance: ' + LABELS[valid(choice) ? choice : 'system'];
  }
  function controls(root = document) {
    const choice = document.documentElement.dataset.appearance || 'system';
    const full = labelOf(choice);
    root.querySelectorAll('[data-appearance]').forEach(el => {
      el.value = choice;
      const wrap = typeof el.closest === 'function' ? el.closest('.top-appearance') : null;
      if (wrap) {
        const key = 'appearance.current.' + choice;
        wrap.title = full;
        wrap.dataset.choice = choice;
        wrap.dataset.i18nTitle = key;
        el.setAttribute('aria-label', full);
        el.setAttribute('data-i18n-aria-label', key);
        globalThis.LastbookI18n?.apply(wrap);
      }
    });
  }
  function onChange(fn) {
    if (typeof fn === 'function') listeners.add(fn);
    return () => listeners.delete(fn);
  }
  function apply(choice) {
    if (!valid(choice)) choice = 'system';
    const html = document.documentElement;
    html.dataset.appearance = choice;
    html.dataset.theme = choice === 'system' ? (system.matches ? 'dark' : 'light') : choice;
    document.querySelectorAll('meta[name="theme-color"]').forEach(el => {
      el.content = html.dataset.theme === 'dark' ? '#1e1e1f' : '#ffffff';
    });
    controls();
    for (const fn of listeners) {
      try { fn(html.dataset.theme, choice) } catch { }
    }
  }
  function set(choice) {
    if (!valid(choice)) return false;
    apply(choice);
    try {
      localStorage.setItem('sg.theme', choice);
      return true;
    } catch {
      if (typeof onSaveError === 'function') onSaveError();
      return false;
    }
  }
  function setSaveErrorHandler(fn) { onSaveError = typeof fn === 'function' ? fn : null }
  let choice = 'system';
  try { choice = localStorage.getItem('sg.theme') || 'system' } catch { }
  apply(choice);
  system.addEventListener('change', () => {
    if (document.documentElement.dataset.appearance === 'system') apply('system');
  });
  if (typeof document.addEventListener === 'function') {
    document.addEventListener('DOMContentLoaded', () => controls());
    document.addEventListener('change', e => {
      if (!e.target || typeof e.target.matches !== 'function' || !e.target.matches('[data-appearance]')) return;
      set(e.target.value);
    });
  }
  return { apply, controls, onChange, set, setSaveErrorHandler, labelOf };
})();
