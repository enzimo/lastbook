'use strict';
/* Lastbook setup: choose a library and the local AI, then download, check, unpack and switch. The contract is docs/SETUP-API.md.
   Works on its own page in setup mode (no library, so none of /api/topics and the rest) and inside the app (Library → Library and local AI).
   Views: manage (what is here now), choose (what to get), job (progress, pause, errors), done. Plain fetch: in the app the bridge adds the key. */
(() => {
  const $ = s => document.querySelector(s);
  const main = $('#main'), live = $('#live');
  const languageHasFocus = () => $('#languageSettings')?.contains(document.activeElement);
  const esc = s => String(s == null ? '' : s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const WIN = document.documentElement.classList.contains('plat-win');
  const UNIT = WIN ? 1024 : 1000;   // each system's own way of counting a gigabyte, so the numbers match Finder or Explorer
  // In a browser over the web service (docs/WEB-SERVICE.md) the server has no file picker and its folders are not the reader's
  const IN_WINDOW = location.protocol === 'lastbook:' || location.hostname === 'lastbook.invalid';
  const CAN = { removeAi: true, repair: true, pick: IN_WINDOW };   // one switch each, should a build of the engine be without remove-ai or repair
  const MANAGE_ASKED = /manage/.test(location.hash);   // #manage: the bridge allows no ?query on the top page

  const ICO = {
    disk: '<rect x="3" y="5" width="18" height="14" rx="3"/><path d="M7 15h.01M11 15h6"/>',
    chip: '<rect x="6" y="6" width="12" height="12" rx="2"/><path d="M9 2v4M15 2v4M9 18v4M15 18v4M2 9h4M2 15h4M18 9h4M18 15h4"/>',
    gpu: '<rect x="2" y="6" width="20" height="12" rx="2"/><circle cx="9" cy="12" r="3"/><path d="M15 10h3M15 14h3"/>',
    book: '<path d="M4 4v16M9 4v16M14 5l4 15M3 20h18"/>',
    ai: '<path d="M4 5h16v11H9l-5 4z"/><path d="M9 9.5h6M9 12.5h4"/>',
    ok: '<circle cx="12" cy="12" r="9"/><path d="m8 12 3 3 5-6"/>',
    folder: '<path d="M3 7a2 2 0 0 1 2-2h4l2 2h8a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/>',
    warn: '<path d="M12 3 2 20h20z"/><path d="M12 10v4M12 17h.01"/>',
    file: '<path d="M6 3h8l4 4v14H6z"/><path d="M14 3v4h4"/>',
    pause: '<path d="M9 6v12M15 6v12"/>',
    play: '<path d="m8 5 11 7-11 7z"/>',
    back: '<path d="M15 18 9 12l6-6"/>',
    x: '<path d="M6 6l12 12M18 6 6 18"/>',
    retry: '<path d="M20 11a8 8 0 1 0-2.3 5.7"/><path d="M20 4v7h-7"/>',
    repair: '<path d="M14.7 6.3a4 4 0 0 0-5.4 5.2L3 17.8 6.2 21l6.3-6.3a4 4 0 0 0 5.2-5.4l-2.6 2.6-2.4-.6-.6-2.4z"/>',
    down: '<path d="M12 5v14M5 12l7 7 7-7"/>',
    up: '<path d="M12 19V5M5 12l7-7 7 7"/>',
    map: '<path d="M9 4 3 6v14l6-2 6 2 6-2V4l-6 2z"/><path d="M9 4v14M15 6v14"/>',
    trash: '<path d="M4 7h16M10 11v6M14 11v6M6 7l1 13h10l1-13M9 7V4h6v3"/>',
  };
  const ico = (k, cls) => `<svg viewBox="0 0 24 24" aria-hidden="true"${cls ? ` class="${cls}"` : ''}>${ICO[k] || ''}</svg>`;
  // Translatable text: the English stays in the markup, and the key (with any values) lets the chosen language replace it.
  const i18n = (key, params) => ` data-i18n="${key}"${params ? ` data-i18n-params="${esc(JSON.stringify(params))}"` : ''}`;
  const tr = scope => globalThis.LastbookI18n?.apply(scope, el => {
    const p = el.getAttribute('data-i18n-params');
    try { return p ? JSON.parse(p) : undefined } catch { return undefined }
  });

  /* ------------------------------------------------------------ numbers */
  function size(b) {
    if (b == null || !isFinite(b)) return '';
    const g = b / UNIT ** 3;
    if (g >= 100) return Math.round(g).toLocaleString() + ' GB';
    if (g >= 1) return g.toFixed(1) + ' GB';
    const m = b / UNIT ** 2;
    return (m >= 10 ? Math.round(m) : m.toFixed(1)) + ' MB';
  }
  const ram = b => Math.round(b / 1024 ** 3) + ' GB';   // memory is counted in binary by both systems
  const rate = bps => bps > 0 ? (bps / UNIT ** 2 >= 10 ? Math.round(bps / UNIT ** 2) : (bps / UNIT ** 2).toFixed(1)) + ' MB/s' : '';
  function eta(s) {
    if (s == null || !isFinite(s) || s < 0) return '';
    if (s < 60) return 'under a minute left';
    const m = Math.round(s / 60);
    if (m < 60) return `about ${m} min left`;
    const h = Math.floor(m / 60), r = m % 60;
    return `about ${h} h${r ? ` ${r} min` : ''} left`;
  }
  const retryIn = s => `The server is busy. Retrying in ${s < 60 ? 'under a minute' : Math.ceil(s / 60) + ' min'}`;
  const home = p => String(p || '').replace(/^\/Users\/[^/]+/, '~').replace(/^[A-Z]:\\Users\\[^\\]+\\/i, '');   // ~/… on a Mac; Documents\… on Windows, as Explorer names it

  /* ------------------------------------------------------------ the engine */
  async function call(path, body) {
    const opts = body === undefined ? {} : { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body) };
    let r; try { r = await fetch('/api/setup/' + path, opts) } catch { throw Object.assign(new Error('Lastbook did not answer. Close it and open it again.'), { status: 0 }) }
    let d = null; try { d = await r.json() } catch { }
    if (!r.ok && !(d && (d.error || d.need_bytes))) throw Object.assign(new Error(r.status === 404 ? 'Not available.' : 'Lastbook sent an unreadable reply.'), { status: r.status });
    return d;
  }
  const errCode = e => e && (typeof e === 'object' ? e.code : null);
  const errText = e => e && (typeof e === 'object' ? e.message || e.error : e);

  /* ------------------------------------------------------------ state */
  let S = null;           // GET state
  let view = 'choose';
  const CLOUD_POLL_MS = 3000, CLOUD_POLLS = 20;   // the iCloud count runs in the engine's background: ask again for about a minute
  let cloudPolls = 0, cloudT = null, cloudFor = '';   // one timer for the open library (cloudFor), at most CLOUD_POLLS asks
  let choice = { pack: null, ai: false, states: null };   // states: the ticked states (a Set), null until the person changes it
  let folder = '';
  let shortfall = null;   // the answer to a start that had no room: {need_bytes, free_bytes}
  let pollT = 0;
  let confirmCancel = false, confirmRemove = false, confirmOld = false, cancelling = false;
  let note = '', noteOk = false;
  let emptyTries = 0;     // times state was asked again because the manifest came back with no libraries
  let shown = '';         // the state answer the screen last drew: a background answer the same as it draws nothing
  let repair = null;      // a repair under way: {fixed} turns true once it had to download something; {sure}: this page saw it from the start
  /* a Custom library (engine/setup/custom.py): C is GET custom; pick the groups ticked and single records added or taken out */
  let C = null, pick = null, cPoll = 0;
  const open = new Set(), itemsOf = {}, foldOpen = new Set();   // groups shown open, their records once fetched, sections unfolded
  let U = null;           // GET updates: {supported, notify}. null (an engine without it, or the server version's {supported: false}): no control

  /* "Notify me about app updates": the first-run choose screen and Settings. Off until the person ticks it; only their own change
     is saved (POST updates), on its own, so it never holds up or changes an install. Changes are sent one after another, in order. */
  let updQ = Promise.resolve();
  const updatesBox = () => U && U.supported ? `<label class="s-check"><input type="checkbox" id="updBox"${U.notify ? ' checked' : ''} aria-describedby="updHint">
      <span><b data-i18n="setup.notifyUpdates">Notify me about app updates</b><small id="updHint" data-i18n="setup.notifyUpdatesHint">Lastbook checks once a day while the app is open and online.</small></span></label>
      <p class="s-note" id="updNote" role="status" hidden></p>` : '';
  function wireUpdates() {
    const b = $('#updBox'); if (!b) return;
    b.onchange = () => { const want = b.checked; updQ = updQ.then(() => saveUpdates(want)) };
  }
  async function saveUpdates(want) {
    const r = await call('updates', { notify: want }).catch(e => ({ error: e.message }));
    const b = $('#updBox'), n = $('#updNote');
    if (!r || r.error) {
      if (b) b.checked = !!(U && U.notify);
      if (n) { n.hidden = false; n.textContent = (r && r.error) || 'Lastbook could not save this setting. Try again.' }
      return;
    }
    U = { ...r, supported: true };
    if (n) n.hidden = true;
  }

  const packs = () => (S.manifest && S.manifest.packs) || [];
  const model = () => ((S.manifest && S.manifest.models) || [])[0] || null;
  const cur = () => S.current || null;
  const packById = id => packs().find(p => p.id === id);
  const isCustom = () => choice.pack === 'custom';
  function packNeedsInstall(pack) {
    if (!pack) return false;
    const current = cur();
    if (!current || pack.id !== current.pack) return true;
    return Boolean(pack.revision && pack.revision !== current.content_revision);
  }

  /* state maps (docs/SETUP-API.md, State maps). The person picks the state; Lastbook never looks for where it is */
  const maps = () => ((S.manifest && S.manifest.maps) || []).slice().sort((a, b) => String(a.title).localeCompare(String(b.title)));   // by name, as people look for theirs
  const mapById = id => maps().find(m => m.id === id);
  const mapName = id => id === 'us' ? 'the whole US' : (mapById(id) || {}).title || id;
  /* the detailed map the library will have once the chosen pack is in: the person's state map, or the one the pack carries */
  const PACK_MAP = { medium: 'CA', all: 'us' };   // what the packs carry today; a manifest packs[].map, when there, wins
  const packMap = id => { const p = packById(id) || {}; return p.map || PACK_MAP[id] || null };   // validate() nulls an omitted packs[].map, so a null falls back to what the pack carries
  const addresses = () => (S.manifest && S.manifest.address_indexes) || [];
  const addressById = id => addresses().find(a => a.id === id);
  const willInstall = () => !isCustom() && packNeedsInstall(packById(choice.pack));
  /* the states the map holds before this choice: the chosen pack's own when a pack is installed, else the open library's ('us': every state) */
  function startStates() {
    const c = cur() || {};
    if (isCustom() && !cur()) return [];   // a new Custom library has no map of its own: it is built from the states ticked
    if (!cur() || willInstall()) { const m = packMap(choice.pack); return m === 'us' ? 'us' : m && m !== 'base' ? [m] : [] }
    if (c.map === 'us') return 'us';
    return c.maps || (/^[A-Z]{2}$/.test(c.map || '') ? [c.map] : []);
  }
  const haveAddr = () => cur() ? cur().address_indexes || [] : [];
  const ticked = () => choice.states || new Set([...(startStates() === 'us' ? [] : startStates()), ...haveAddr()]);
  const sameSet = (a, b) => a.length === b.length && a.every(x => b.includes(x));
  /* what the checklist asks for, by the engine's own rule (engine/setup/api.py, _plan_maps): only additions are added to the map
     there now; anything else builds the map again from the ticked states, which then all download; none ticked leaves the base */
  function mapPlan() {
    const start = startStates(), want = [...ticked()].sort();
    let fetch = [], base = null;
    if (start !== 'us' && !sameSet(want, start)) {
      if (start.length && start.every(x => want.includes(x)) ) { base = 'keep'; fetch = want.filter(x => !start.includes(x)) }
      else if (!want.length) base = 'derive';
      else { base = 'first'; fetch = want }
    }
    const combine = base !== null && !(base === 'first' && fetch.length === 1);
    const have = haveAddr();
    const addAddr = want.filter(x => !have.includes(x) && addressById(x) && addressById(x).available !== false).map(addressById);
    const dropAddr = cur() ? have.filter(x => !want.includes(x)) : [];
    const copy = combine && base !== 'first' && !willInstall() ? (cur() || {}).map_bytes || 0 : 0;
    return { start, want, base, combine, fetch: fetch.map(mapById).filter(Boolean), addAddr, dropAddr, copy,
             adds: start === 'us' ? [] : want.filter(x => !start.includes(x)), removes: start === 'us' ? [] : start.filter(x => !want.includes(x)) };
  }
  const listNames = ids => ids.map(mapName).join(', ').replace(/, ([^,]*)$/, ' and $1');
  const mapMissing = () => (!cur() || isCustom()) && !ticked().size && !(isCustom() && cur() && (startStates() === 'us' || startStates().length));
  function packSummary(p) {
    const text = p.summary || '';
    if (p.id !== 'medium' || !maps().length) return text;
    // The manifest describes the archive's bundled map. Setup replaces it with the chosen state map.
    const want = [...ticked()];
    return text.replace(/\ba detailed map of California\b/, () => want.length ? 'detailed maps of ' + listNames(want.sort()) : 'the base map only');
  }
  const packDl = p => p.download_bytes || (p.files || []).reduce((n, f) => n + (f.size || 0), 0);
  const SEP = WIN ? '\\' : '/', DATA = 'LastbookData';
  const asData = p => /[\\/]LastbookData[\\/]?$/i.test(p) ? p.replace(/[\\/]$/, '') : String(p).replace(/[\\/]$/, '') + SEP + DATA;
  /* a file already on this computer, of the right size, for a pack or the model: setup uses it instead of downloading */
  const foundFor = (kind, id) => (S.found || []).find(f => f.kind === kind && (f.size_ok !== false) && (kind === 'model' || f.id === id || f.pack === id));
  const aiFits = () => !!(S.hardware && S.hardware.ai && S.hardware.ai.fits);

  function diskFor(path) {
    const ds = (S.hardware && S.hardware.disks) || [];
    const norm = s => WIN ? String(s).toLowerCase().replace(/\//g, '\\') : String(s);
    const p = norm(path);
    let best = null;
    for (const d of ds) if (p.startsWith(norm(d.path)) && (!best || d.path.length > best.path.length)) best = d;
    return best || (path ? null : ds[0] || null);   // a folder on a disk the engine did not report: its free space is not known here
  }
  const diskName = d => !d ? 'this disk' : d.name || (WIN ? ((String(d.path).match(/^[A-Z]:/i) || [''])[0].toUpperCase() || 'this disk')   // C:, D:; not "THIS DISK"
    : /^\/Volumes\/[^/]+/.test(d.path) ? d.path.split('/')[2] : /Linux/.test(navigator.platform || '') ? 'this computer' : 'this Mac');
  // "free on …" for a disk, translatable: the three words above have their own messages, a real disk name is a value.
  const FREE_ON = { 'this disk': 'ThisDisk', 'this computer': 'ThisComputer', 'this Mac': 'ThisMac' };
  const freeOn = (d, prefix) => { const name = diskName(d), own = FREE_ON[name]; return own ? i18n(prefix + own) : i18n(prefix, { disk: name }) };

  function plan() {   // what the current choice adds: bytes to download, space it needs (download + unpacked + 2 GB, as the engine counts)
    const c = cur() || {};
    let dl = 0, need = 0;
    const p = packById(choice.pack);
    if (packNeedsInstall(p)) {
      const got = foundFor('pack', p.id);
      if (!got) dl += packDl(p);
      need += (got ? 0 : packDl(p)) + (p.installed_bytes || 0);
      if (p.id === c.pack) need += c.map_bytes || 0;
    }
    if (isCustom()) { const e = customEstimate(); dl += e; need += e + (C && C.state === 'ready' ? 4 * 128 * 1024 ** 2 : 0) }
    const m = model();
    if (choice.ai && m && !c.model && aiFits()) { const got = foundFor('model'); if (!got) { dl += m.size || 0; need += m.size || 0 } else need += m.size || 0 }
    const mp = mapPlan();
    for (const x of mp.fetch) { const got = foundFor('map', x.id); if (!got) dl += packDl(x); need += (got ? 0 : packDl(x)) + (x.installed_bytes || 0) }
    for (const a of mp.addAddr) { dl += packDl(a); need += packDl(a) + (a.installed_bytes || 0) }
    need += mp.copy;
    if (need) need += 2 * 1000 ** 3;
    return { dl, need };
  }

  async function load(bg) {
    const was = view;
    const upd = bg ? null : call('updates').catch(() => null);   // alongside state: a missing route only hides the control. Not asked again in the background
    let s;
    try { s = await call('state') }
    catch (e) {
      if (bg) return;
      main.innerHTML = `<div class="s-err" role="alert">${ico('warn')}<div><b data-i18n="setup.error">Setup could not start.</b><p>${esc(e.message)}</p><p><button class="btn" id="again" data-i18n="setup.tryAgain">Try again</button></p></div></div>`;
      globalThis.LastbookI18n?.apply(main);
      $('#again').onclick = () => load();
      return;
    }
    if (bg && view === 'job') return;   // a job started while this was asked: the answer is older than it
    const same = bg && JSON.stringify(s) === shown;
    shown = JSON.stringify(s);
    S = s;
    // The person moved on while this was asked (Copy, say), or is on a screen without the lists: the newer lists wait for
    // when they come back, and the screen they are on stays.
    if (bg && (view !== was || (view !== 'manage' && view !== 'choose'))) { askAgain(); return }
    const rf = (S.recommend || {}).folder;
    folder = folder || (cur() && cur().folder) || S.default_folder || (rf ? asData(rf) : '');
    if (!choice.pack) {
      const rec = S.recommend || {};
      const small = packById('small');
      choice.pack = small && small.available !== false ? 'small' : null;
      choice.ai = !!rec.ai && aiFits();
      if (cur()) { choice.pack = cur().pack; choice.ai = !!cur().model }
    }
    if (!bg) { const u = await upd; U = u && !u.error ? u : null }   // a background answer keeps what the first load found, with no second wait
    const j = S.job;
    if (j && j.state && j.state !== 'done' && (j.stopping || !(j.state === 'failed' && errCode(j.error) === 'cancelled'))) view = 'job';
    else if (j && j.state === 'done') view = (j.copy || j.check) && cur() ? 'manage' : 'done';   // a finished copy, or Check now: back to Library and local AI
    else if (cur() || S.mode === 'manage' || MANAGE_ASKED) view = cur() ? 'manage' : 'choose';
    $('#sBack').hidden = !cur();
    if (!bg) render(true);
    else if (!same) keepFocus(() => render(false));   // a background answer updates the screen without moving focus or scrolling
    askAgain();
  }
  // From source there is no bundled manifest: the engine may still be fetching it. Ask again while the list is empty.
  function askAgain() {
    if (!packs().length && view !== 'job' && emptyTries++ < 8) setTimeout(() => { if (!packs().length && view !== 'job') load(true).then(() => { if (view === 'job') poll() }) }, 2500);
  }

  /* ------------------------------------------------------------ views */
  function render(focus) {
    clearTimeout(pollT);
    shapeKey = '';
    if (view === 'manage') manageView();
    else if (view === 'choose') chooseView();
    else if (view === 'job') jobView(S.job);
    else if (view === 'done') doneView();
    else if (view === 'copy') copyView();
    if (focus && !languageHasFocus()) { const h = main.querySelector('h1'); if (h) { h.tabIndex = -1; h.focus({ preventScroll: true }) } scrollTo(0, 0) }
  }
  function keepFocus(draw) {   // the control that had focus has it again after the redraw, so a keyboard user stays where they were
    const a = document.activeElement, inMain = a && a !== main && main.contains(a);
    const sel = !inMain ? '' : a.id ? '#' + CSS.escape(a.id) : a.dataset && a.dataset.act ? `[data-act="${CSS.escape(a.dataset.act)}"]`
      : a.name ? `[name="${CSS.escape(a.name)}"][value="${CSS.escape(a.value)}"]` : '';
    draw();
    const back = sel && main.querySelector(sel);
    if (back && !back.disabled) back.focus({ preventScroll: true });
  }
  function go(v) { view = v; confirmCancel = confirmRemove = confirmOld = false; note = ''; srv.open = false; srv.note = ''; if (v === 'manage' || v === 'choose') repair = null; render(true) }

  /* ---- this computer */
  function computer() {
    const h = S.hardware || {}, d = diskFor(folder), tiles = [];
    if (d) tiles.push([ico('disk'), size(d.free_bytes), `<span${freeOn(d, 'setup.freeOn')}>free on ${esc(diskName(d))}</span>`]);
    if (h.ram_bytes) tiles.push([ico('chip'), ram(h.ram_bytes), h.unified_memory ? `<span${i18n('setup.memoryShared')}>memory, shared with graphics</span>` : `<span${i18n('setup.memory')}>memory</span>`]);
    if (!h.unified_memory) {
      const g = (h.gpus || []).slice().sort((a, b) => (b.vram_bytes || 0) - (a.vram_bytes || 0))[0];
      tiles.push(g ? [ico('gpu'), g.vram_bytes ? ram(g.vram_bytes) : '—', `<span${i18n('setup.graphics', { name: g.name })}>graphics: ${esc(g.name)}</span>`]
        : [ico('gpu'), `<span${i18n('setup.none')}>None</span>`, `<span${i18n('setup.noGraphics')}>graphics card for the AI</span>`]);
    }
    return `<section class="s-pc" aria-label="This computer" data-i18n-aria-label="setup.thisComputer">${tiles.map(t => `<div class="s-tile">${t[0]}<b>${t[1]}</b><small>${t[2]}</small></div>`).join('')}</section>`;
  }
  function recommendLine() {
    const r = S.recommend || {}, p = packById(r.pack);
    if (!p) return r.why ? `<p class="s-rec bad">${ico('warn')}<span>${esc(r.why)}</span></p>` : '';
    const ai = r.ai && aiFits(), what = `${esc(p.title)}${ai ? ' with the local AI' : ''}`;
    return `<p class="s-rec">${ico('ok')}<span><b${i18n(ai ? 'setup.suggestedWithAi' : 'setup.suggestedLibrary', { library: p.title })}>Suggested: ${what}.</b> ${esc(r.why || '')}</span></p>`;
  }

  /* ---- choose */
  function chooseView() {
    const c = cur(), m = model();
    const packCards = packs().map(p => {
      const update = c && c.pack === p.id && packNeedsInstall(p);
      const off = p.available === false, here = c && c.pack === p.id && !update, rec = (S.recommend || {}).pack === p.id && !c;
      const badge = off ? `<span class="s-badge later"${i18n('setup.comingLater')}>Coming later</span>` : update ? `<span class="s-badge rec"${i18n('setup.updateAvailable')}>Update available</span>` : here ? `<span class="s-badge here"${i18n('setup.installed')}>Installed</span>` : rec ? `<span class="s-badge rec"${i18n('setup.suggested')}>Suggested</span>` : '';
      return `<label class="s-opt${off ? ' off' : ''}">
        <input type="radio" name="pack" value="${esc(p.id)}"${choice.pack === p.id ? ' checked' : ''}${off ? ' disabled' : ''}>
        <span class="s-opt-in"><span class="s-opt-h"><b>${esc(p.title)}</b>${badge}</span>
        <small data-pack-summary="${esc(p.id)}">${esc(packSummary(p))}</small>
        <span class="s-sizes">${off ? `<span${i18n('setup.notReady')}>Not ready to download yet</span>` : here ? `<span${i18n('setup.onThisComputer')}>On this computer</span>` : `${foundFor('pack', p.id) ? `<span${i18n('setup.alreadyDownloaded')}>Already downloaded</span>` : `<span${i18n('setup.sizeDownload', { size: size(packDl(p)) })}>${size(packDl(p))} download</span>`}<span${i18n('setup.sizeOnDisk', { size: size(p.installed_bytes) })}>${size(p.installed_bytes)} on disk</span>`}</span></span></label>`;
    }).join('');
    let ai = '';
    if (m && m.available !== false) {
      const has = c && c.model;
      ai = aiFits() || has
        ? `<label class="s-opt s-ai"><input type="checkbox" id="aiBox"${choice.ai || has ? ' checked' : ''}${has ? ' disabled' : ''}>
            <span class="s-opt-in"><span class="s-opt-h"><b${i18n('setup.localAi')}>Local AI</b>${has ? `<span class="s-badge here"${i18n('setup.installed')}>Installed</span>` : (S.recommend || {}).ai && !c ? `<span class="s-badge rec"${i18n('setup.suggested')}>Suggested</span>` : `<span class="s-badge"${i18n('setup.optional')}>Optional</span>`}</span>
            <small${i18n('setup.localAiAbout')}>Answers questions from the library, in plain words. Works offline.</small>
            <span class="s-sizes">${has ? `<span${i18n('setup.onThisComputer')}>On this computer</span>` : foundFor('model') ? `<span${i18n('setup.alreadyDownloaded')}>Already downloaded</span>` : `<span${i18n('setup.aboutDownload', { size: size(m.size) })}>About ${size(m.size)} download</span>`}</span></span></label>`
        : `<div class="s-opt s-ai off" role="group" aria-label="Local AI" data-i18n-aria-label="setup.localAi"><span class="s-opt-in"><span class="s-opt-h"><b${i18n('setup.localAi')}>Local AI</b><span class="s-badge later"${i18n('setup.notForThisComputer')}>Not for this computer</span></span>
            <small>${esc((S.hardware.ai && S.hardware.ai.why) || 'This computer does not have enough memory for it.')}</small></span></div>`;
    }
    const found = (S.found || []).map((f, i) => f.rejected ? `<div class="s-found off">${ico('file')}<span><b>${esc(f.name || f.path.split(/[\\/]/).pop())}</b><small>${esc(home(f.path))} · doesn’t match the published file, so it is not used</small></span></div>`
      : f.size_ok === false ? '' : `<div class="s-found">${ico(f.kind === 'library' ? 'folder' : 'file')}<span><b${f.kind === 'library' ? i18n('setup.foundLibrary') : f.kind === 'model' ? i18n('setup.foundAi') : packById(f.id) ? i18n('setup.libraryOf', { library: packById(f.id).title }) : ''}>${esc(f.kind === 'library' ? 'A Lastbook library' : f.kind === 'model' ? 'The local AI file' : (packById(f.id) ? packById(f.id).title + ' library' : f.title || f.name))}</b><small>${esc(home(f.path))}${f.size ? ' · ' + size(f.size) : ''}</small></span>
        <button class="btn plain" data-use="${i}"${i18n('setup.useFound')}>Use the file you already have</button></div>`).join('');

    main.innerHTML = `${c ? `<button class="s-link" id="toManage">${ico('back')}<span data-i18n="setup.settingsTitle">Library and local AI</span></button>` : ''}
      ${c ? '<h1 data-i18n="setup.changeLibrary">Change the library</h1>' : '<h1 data-i18n="setup.title">Set up Lastbook</h1>'}
      ${c ? '' : '<p class="lead" data-i18n="setup.chooseIntro">Choose your library. Lastbook downloads it for offline use; a state map is optional.</p>'}
      ${computer()}
      ${c ? '' : recommendLine()}
      ${found ? `<h2${i18n('setup.foundHere')}>Found on this computer</h2><div class="s-founds">${found}</div>` : ''}
      <section id="mapBox" class="s-map-panel" aria-label="Your local map" data-i18n-aria-label="setup.mapTitle"></section>
      <h2 id="packH" data-i18n="nav.library">Library</h2>
      <div class="s-opts" role="radiogroup" aria-labelledby="packH">${packCards}${customCard()}</div>
      <section id="customBox" class="s-custom" aria-label="What the Custom library includes" hidden></section>
      ${ai ? `<h2${i18n('setup.localAi')}>Local AI</h2>${ai}` : ''}
      ${c ? '' : '<div id="srvSlot"></div>'}
      <section class="s-sum" id="sum" aria-live="polite"></section>
      ${c ? '' : updatesBox()}
      <div class="s-go">
        <button class="btn big" id="start"></button>
        ${c || !CAN.pick ? '' : `<button class="s-link" id="haveLib"${i18n('setup.haveLibrary')}>Choose an existing library folder</button>`}
        ${CAN.pick ? `<button class="s-link" id="haveFile"${i18n('setup.haveFile')}>Choose a library zip or AI model file</button>` : ''}
      </div>
      ${c ? '' : '<p class="s-hint" id="zipHint" data-i18n="setup.zipHint">A library zip is installed as it is, on its own. The local AI, a map and address search can be added after, from Library and local AI.</p>'}
      <p class="s-note" id="haveNote" hidden></p>`;
    main.querySelectorAll('input[name=pack]').forEach(r => r.onchange = () => { choice.pack = r.value; shortfall = null; mapSection(); customSection(); summary() });
    const box = $('#aiBox'); if (box && !box.disabled) box.onchange = () => { choice.ai = box.checked; shortfall = null; summary() };
    main.querySelectorAll('[data-use]').forEach(b => b.onclick = () => useFile((S.found || [])[+b.dataset.use].path, b));
    $('#start').onclick = start;
    if ($('#toManage')) $('#toManage').onclick = () => go('manage');
    if ($('#haveLib')) $('#haveLib').onclick = () => haveLibrary(false);
    if ($('#haveFile')) $('#haveFile').onclick = () => haveLibrary(true);
    wireUpdates();
    mapSection();
    customSection();
    summary();
    srv.heading = !ai;   // no Local AI section above: the full row brings its own heading
    renderServer();
    tr(main);
  }
  /* ---- a Custom library: chosen group by group, record by record, from the All library */
  function customCard() {
    const all = packById('all');
    if (!all || all.available === false) return '';
    const here = cur() && cur().pack === 'custom';
    return `<label class="s-opt"><input type="radio" name="pack" value="custom"${isCustom() ? ' checked' : ''}>
      <span class="s-opt-in"><span class="s-opt-h"><b>Custom</b>${here ? '<span class="s-badge here">Installed</span>' : '<span class="s-badge">Choose</span>'}</span>
      <small>Pick the encyclopedias, videos and documents you want from the All library. Only those download.</small>
      <span class="s-sizes"><span>${here ? 'Change what it includes' : 'You choose the size'}</span></span></span></label>`;
  }
  const groupOn = g => pick && pick.groups.has(g.id);
  function itemOn(g, it) { return pick.remove.has(it.id) ? false : pick.add.has(it.id) || groupOn(g) }
  function customEstimate() {
    if (!C || C.state !== 'ready' || !pick) return 0;
    let n = C.core_bytes || 0;
    for (const g of C.groups) {
      const its = itemsOf[g.id];
      if (its) n += its.reduce((t, it) => t + (itemOn(g, it) ? it.bytes : 0), 0);
      else if (groupOn(g)) n += g.bytes;
    }
    return n;
  }
  function startPick() {
    const sel = C.selection;
    pick = sel ? { groups: new Set(sel.groups), add: new Set(sel.add), remove: new Set(sel.remove) }
      : { groups: new Set(C.groups.filter(g => g.default).map(g => g.id)), add: new Set(), remove: new Set() };
  }
  async function customLoad() {
    clearTimeout(cPoll);
    try { C = await call('custom') } catch (e) { C = { state: 'failed', error: e.message } }
    if (C.state === 'ready' && !pick) startPick();
    if (isCustom()) { customSection(); summary() }
    if (C.state === 'loading') cPoll = setTimeout(customLoad, 1000);
  }
  function customSection() {
    const box = $('#customBox');
    if (!box) return;
    box.hidden = !isCustom();
    if (!isCustom()) return;
    if (!C) { box.innerHTML = '<p class="s-hint">Looking for the All library’s list…</p>'; customLoad(); return }
    if (C.state !== 'ready') {
      const busy = C.state === 'loading', pct = busy && C.total ? Math.min(100, C.done / C.total * 100) : 0;
      box.innerHTML = `<h2>What it includes</h2>
        <p class="s-mapnote">Lastbook first reads the All library’s list of what it holds: about 30 MB from the download server.</p>
        ${C.state === 'failed' ? `<p class="s-short">${ico('warn')}<span>${esc(C.error || 'The list could not be read.')}</span></p>` : ''}
        ${busy ? `<div class="s-bar" role="progressbar" aria-label="Reading the list" aria-valuenow="${Math.round(pct)}" aria-valuemin="0" aria-valuemax="100"><i style="width:${pct}%"></i></div><p class="s-hint">Reading the list… ${size(C.done || 0)}</p>`
          : `<p><button class="btn" id="cLoad">${ico('down')}Read the list</button></p>`}`;
      if ($('#cLoad')) $('#cLoad').onclick = async () => { $('#cLoad').disabled = true; try { C = await call('custom-load', {}) } catch (e) { C = { state: 'failed', error: e.message } } customSection(); if (C.state === 'loading') cPoll = setTimeout(customLoad, 1000); else customLoad() };
      return;
    }
    if (!pick) startPick();
    const sect = (kind, title, note, fold) => {
      const gs = C.groups.filter(g => g.kind === kind);
      if (!gs.length) return '';
      const on = gs.filter(groupOn), body = `${note ? `<p class="s-hint">${note}</p>` : ''}${fold ? `<p class="s-acts"><button class="btn plain" data-all="${kind}">All</button><button class="btn plain" data-none="${kind}">None</button></p>` : ''}<div class="s-groups${fold ? ' two' : ''}">${gs.map(groupRow).join('')}</div>`;
      return fold ? `<details class="s-fold" data-kind="${kind}"${foldOpen.has(kind) ? ' open' : ''}><summary><h3>${title}</h3><small data-sum="${kind}">${on.length} of ${gs.length} topics · ${size(on.reduce((n, g) => n + g.bytes, 0))}</small></summary>${body}</details>`
        : `<h3>${title}</h3>${body}`;
    };
    box.innerHTML = `<h2>What it includes</h2>
      <p class="s-mapnote">Tick what you want. Every Custom library also has the course and page images, the reader’s style and the search index (${size(C.core_bytes)}), and its map comes from the states you tick above.</p>
      ${sect('guides', 'Guides', 'The pages and videos the built-in guides point to. Keep these so every guide works.')}
      ${sect('zim', 'Encyclopedias')}
      ${sect('video', 'Videos', 'By topic. Pick opens a topic to choose single videos. A video brings its transcript, captions and picture.', true)}
      ${sect('doc', 'Documents and manuals', 'By topic. Pick opens a topic to choose single documents.', true)}
      <p class="s-hint" id="cTotal"></p>`;
    box.querySelectorAll('[data-g]').forEach(i => i.onchange = () => { const id = i.dataset.g; if (i.checked) pick.groups.add(id); else pick.groups.delete(id); for (const it of itemsOf[id] || []) { pick.add.delete(it.id); pick.remove.delete(it.id) } refreshGroup(id); customTotal() });
    box.querySelectorAll('[data-open]').forEach(b => b.onclick = () => toggleOpen(b.dataset.open));
    box.querySelectorAll('details.s-fold').forEach(d => d.ontoggle = () => { if (d.open) foldOpen.add(d.dataset.kind); else foldOpen.delete(d.dataset.kind) });
    box.querySelectorAll('[data-all],[data-none]').forEach(b => b.onclick = () => {
      const kind = b.dataset.all || b.dataset.none;
      for (const g of C.groups.filter(x => x.kind === kind)) { if (b.dataset.all) pick.groups.add(g.id); else pick.groups.delete(g.id); for (const it of itemsOf[g.id] || []) { pick.add.delete(it.id); pick.remove.delete(it.id) } refreshGroup(g.id) }
      customTotal();
    });
    for (const id of open) fillItems(id);
    customTotal();
  }
  function groupRow(g) {
    const isOpen = open.has(g.id), can = g.kind === 'video' || g.kind === 'doc' || g.kind === 'guides';
    return `<div class="s-group" data-group="${esc(g.id)}"><label class="s-check"><input type="checkbox" data-g="${esc(g.id)}"${groupOn(g) ? ' checked' : ''}><span>${esc(g.title)}</span><small>${g.count > 1 || g.kind !== 'zim' ? g.count + ' · ' : ''}${size(g.bytes)}</small></label>
      ${can ? `<button class="s-link s-more" data-open="${esc(g.id)}" aria-expanded="${isOpen}">${isOpen ? 'Close' : 'Pick'}</button>` : ''}
      <div class="s-items-list" id="it-${esc(g.id)}"${isOpen ? '' : ' hidden'}></div></div>`;
  }
  async function toggleOpen(id) {
    if (open.has(id)) open.delete(id); else open.add(id);
    const row = main.querySelector(`.s-group[data-group="${CSS.escape(id)}"]`), b = row.querySelector('[data-open]'), list = row.querySelector('.s-items-list');
    b.textContent = open.has(id) ? 'Close' : 'Pick'; b.setAttribute('aria-expanded', open.has(id)); list.hidden = !open.has(id);
    if (open.has(id)) fillItems(id);
  }
  async function fillItems(id) {
    const list = $('#it-' + CSS.escape(id)); if (!list) return;
    if (!itemsOf[id]) {
      list.innerHTML = '<p class="s-hint">Loading…</p>';
      try { const r = await call('custom-items', { group: id }); itemsOf[id] = r.items || [] } catch (e) { list.innerHTML = `<p class="s-hint">${esc(e.message)}</p>`; return }
    }
    const g = C.groups.find(x => x.id === id);
    list.innerHTML = itemsOf[id].map(it => `<label class="s-check s-item-pick"><input type="checkbox" data-item="${esc(it.id)}"${itemOn(g, it) ? ' checked' : ''}><span>${esc(it.title)}</span><small>${it.duration ? esc(String(it.duration)) + ' · ' : ''}${size(it.bytes)}</small></label>`).join('');
    list.querySelectorAll('[data-item]').forEach(i => i.onchange = () => {
      const rid = i.dataset.item;
      if (groupOn(g)) { if (i.checked) pick.remove.delete(rid); else pick.remove.add(rid) }
      else { if (i.checked) pick.add.add(rid); else pick.add.delete(rid) }
      refreshGroup(id); customTotal();
    });
    refreshGroup(id); customTotal();
  }
  function refreshGroup(id) {
    const g = C.groups.find(x => x.id === id), box = main.querySelector(`[data-g="${CSS.escape(id)}"]`); if (!g || !box) return;
    const its = itemsOf[id];
    const some = its ? its.filter(it => itemOn(g, it)).length : null;
    box.checked = groupOn(g); box.indeterminate = its ? (groupOn(g) ? some < its.length : some > 0) : false;
    main.querySelectorAll(`#it-${CSS.escape(id)} [data-item]`).forEach(i => { const it = its.find(x => x.id === i.dataset.item); if (it) i.checked = itemOn(g, it) });
  }
  function customTotal() {
    for (const kind of ['video', 'doc']) {
      const el = main.querySelector(`[data-sum="${kind}"]`), gs = C.groups.filter(g => g.kind === kind), on = gs.filter(groupOn);
      if (el) el.textContent = `${on.length} of ${gs.length} topics · ${size(on.reduce((n, g) => n + g.bytes, 0))}`;
    }
    const t = $('#cTotal'); if (t) t.textContent = `About ${size(customEstimate())} with what is ticked. Something in two ticked groups (a guide’s video and its topic) downloads once.`;
    summary();
  }
  /* Map geometry and address indexes are separate downloads, chosen by state: a checklist, so a library can hold several */
  function mapSection() {
    const box = $('#mapBox');
    if (!box) return;
    main.querySelectorAll('[data-pack-summary]').forEach(el => { el.textContent = packSummary(packById(el.dataset.packSummary)) });
    const start = startStates(), on = ticked(), have = haveAddr();
    const rows = maps().map(m => {
      const a = addressById(m.id), here = start === 'us' || start.includes(m.id);
      const aOk = a && a.available !== false;
      const off = !here && m.available === false && !aOk;
      const bytes = (here || start === 'us' ? 0 : packDl(m)) + (aOk && !have.includes(m.id) ? packDl(a) : 0);
      const what = off ? 'coming later' : here && (have.includes(m.id) || !aOk) ? 'on this computer' : bytes ? size(bytes) : 'included';
      return `<label class="s-check${off ? ' off' : ''}" data-name="${esc(String(m.title).toLowerCase())}"><input type="checkbox" value="${esc(m.id)}"${on.has(m.id) ? ' checked' : ''}${off ? ' disabled' : ''}><span>${esc(m.title)}</span><small>${what}</small></label>`;
    }).join('');
    box.innerHTML = `<h2>${ico('map')}Your local maps</h2>
      <p class="s-mapnote">Local streets, buildings, water and places to get help, with street-address search. Tick every state you want. Available offline.</p>
      ${start === 'us' ? '<p class="s-mapnote">All includes every state map. Tick the states you want street-address search for.</p>' : ''}
      <div class="s-checkbar"><input type="search" id="mapFind" class="s-select s-find" placeholder="Find a state" aria-label="Find a state" autocomplete="off">
        <span class="s-count" id="mapCount"></span></div>
      <div class="s-checks" role="group" aria-label="States" aria-describedby="mapHint">${rows}</div>
      <p class="s-hint" id="mapHint"></p>`;
    box.querySelectorAll('.s-checks input').forEach(i => i.onchange = () => {
      const next = new Set(ticked()); if (i.checked) next.add(i.value); else next.delete(i.value);
      choice.states = next; shortfall = null; mapHint(); summary();
      main.querySelectorAll('[data-pack-summary]').forEach(el => { el.textContent = packSummary(packById(el.dataset.packSummary)) });
    });
    $('#mapFind').oninput = e => { const q = e.target.value.trim().toLowerCase(); box.querySelectorAll('.s-check').forEach(l => { l.hidden = !!q && !l.dataset.name.includes(q) }) };
    mapHint();
  }
  function mapHint() {
    const h = $('#mapHint'); if (!h) return;
    const mp = mapPlan(), parts = [];
    $('#mapCount').textContent = mp.want.length ? `${mp.want.length} ticked` : '';
    if (mapMissing()) { h.textContent = 'Tick at least one state to continue.'; return }
    if (mp.adds.length) parts.push('Adds ' + listNames(mp.adds) + '.');
    if (mp.removes.length) parts.push('Removes ' + listNames(mp.removes) + '.');
    if (mp.base === 'first' && mp.removes.length && mp.want.length > 1) parts.push('A combined map can’t be taken apart, so the states you keep download again.');
    if (mp.base === 'derive') parts.push('Only the base map stays: roads, water and places everywhere, without local detail.');
    if (mp.addAddr.length && !mp.adds.length && mp.start !== 'us') parts.push('Street-address search is added for ' + listNames(mp.addAddr.map(a => a.id)) + '.');
    if (mp.start === 'us' && mp.addAddr.length) parts.push('Street-address search for ' + listNames(mp.addAddr.map(a => a.id)) + '.');
    if (mp.dropAddr.length && mp.start === 'us') parts.push('Street-address search goes for ' + listNames(mp.dropAddr) + '.');
    const dl = mp.fetch.reduce((n, x) => n + packDl(x), 0) + mp.addAddr.reduce((n, a) => n + packDl(a), 0);
    if (dl) parts.push(`${size(dl)} to download.`);
    h.textContent = parts.join(' ') || (mp.want.length ? 'These maps are what you have now.' : 'No state map: the base map only.');
  }
  function summary() {
    const { dl, need } = plan(), d = diskFor(folder), free = d ? d.free_bytes : null;
    const short = shortfall || (need && free != null && free < need ? { need_bytes: need, free_bytes: free } : null);
    const pct = need && free ? Math.min(100, need / free * 100) : short ? 100 : 0;
    const c = cur();
    $('#sum').innerHTML = need ? `
      <div class="s-nums"><span><small${i18n('setup.download')}>Download</small><b${dl ? '' : i18n('setup.none')}>${dl ? size(dl) : 'None'}</b></span><span><small${i18n('setup.spaceNeeded')}>Space needed</small><b>${size(short ? short.need_bytes : need)}</b></span><span><small${freeOn(d, 'setup.sumFreeOn')}>Free on ${esc(diskName(d))}</small><b${short || free != null ? '' : i18n('setup.checkedAtStart')}>${short ? size(short.free_bytes) : free != null ? size(free) : 'Checked at start'}</b></span></div>
      ${free == null && !short ? '' : `<div class="s-meter${short ? ' bad' : ''}" role="img" aria-label="Uses ${Math.round(pct)} percent of the free space"><i style="width:${pct}%"></i></div>`}
      ${short ? `<p class="s-short">${ico('warn')}<span>Not enough room: this needs ${size(short.need_bytes)}, and ${esc(diskName(d))} has ${size(short.free_bytes)} free. Pick a smaller library or another folder.</span></p>` : ''}
      ${folderRow()}`
      : `<p class="s-nothing"${i18n(c ? 'setup.haveNow' : 'setup.pickLibrary')}>${c ? 'This is what you have now.' : 'Pick a library.'}</p>${c ? '' : folderRow()}`;
    const b = $('#start');
    const mp = mapPlan(), onlyDrop = c && !need && mp.dropAddr.length > 0;
    b.disabled = (!need && !onlyDrop) || !!short || mapMissing() || (isCustom() && (!C || C.state !== 'ready' || !pick));
    const newPack = c && packNeedsInstall(packById(choice.pack)), newAi = c && choice.ai && !c.model, newMap = c && mp.base !== null, newAddresses = c && mp.addAddr.length > 0;
    const parts = [newPack && packById(choice.pack).title, newAi && 'the local AI', newMap && (mp.want.length ? 'the new map' : 'the base map'), newAddresses && !newMap && 'offline address search'].filter(Boolean);
    b.textContent = mapMissing() ? 'Tick a state to continue' : isCustom() ? (C && C.state === 'ready' ? (c && c.pack === 'custom' ? 'Change the Custom library' : 'Download and install the Custom library') : 'Read the list first') : !c ? 'Download and install' : parts.length ? 'Get ' + parts.join(parts.length > 2 ? ', ' : ' and ').replace(/, ([^,]*)$/, ' and $1') : onlyDrop ? 'Remove address search for ' + listNames(mp.dropAddr) : 'Nothing to add';
    let key = mapMissing() || isCustom() || onlyDrop ? null : !c ? 'setup.install' : parts.length ? null : 'setup.nothingToAdd';
    if (newPack && choice.pack === c.pack && !mapMissing()) { b.textContent = 'Download and install update'; key = 'setup.installUpdate' }
    if (key) b.setAttribute('data-i18n', key);
    else { b.removeAttribute('data-i18n'); b.removeAttribute('lang'); b.removeAttribute('dir') }
    tr($('#sum')); tr(b);
    const ch = $('#chFolder'); if (ch) ch.onclick = pickFolder;
  }
  const folderRow = () => `<div class="s-folder">${ico('folder')}<span><small${i18n('setup.savesTo')}>Saves to</small><b title="${esc(folder)}">${esc(home(folder))}</b></span>${cur() || !CAN.pick ? '' : `<button class="btn plain" id="chFolder"${i18n('setup.change')}>Change…</button>`}</div>`;

  async function pickFolder() {
    const b = $('#chFolder'); b.disabled = true;
    try {
      const r = await call('pick', {});
      if (r && r.path) {
        folder = asData(r.path);
        if (r.free_bytes != null) (S.hardware.disks = S.hardware.disks || []).push({ path: r.path, name: r.disk, free_bytes: r.free_bytes });   // the chosen place's own disk
        shortfall = null;
        const pc = main.querySelector('.s-pc'); if (pc) { pc.outerHTML = computer(); tr(main.querySelector('.s-pc')) }
      }
      summary();
    } catch { b.disabled = false; b.textContent = 'Can’t change here'; b.setAttribute('data-i18n', 'setup.cantChange'); tr(b) }
  }
  async function haveLibrary(files, btn, only) {
    const n = $('#haveNote');
    try {
      const r = await call('pick', { files });
      if (r && r.path) return useFile(r.path, btn || $(files ? '#haveFile' : '#haveLib'), only);
      if (r && (r.cancelled || r.path === null)) return;
      throw 0;
    } catch {
      n.hidden = false;
      n.textContent = 'The picker could not open. Try choosing the file or folder again.';
    }
  }
  async function useFile(path, btn, only) {
    if (btn) btn.disabled = true;
    try {
      const r = await call('use', { path, folder, ...only });   // a library zip goes to the folder chosen on screen, as it is: nothing is downloaded
      if (r && r.error) throw new Error(r.error);
      if (r && r.noted) {   // a model, map or address file kept for the start that follows; only the model is the AI's tick
        S = await call('state').catch(() => S);
        const kind = r.kind || 'model';
        if (kind === 'model') choice.ai = true;
        chooseView(); const n = $('#haveNote'); n.hidden = false;
        const what = kind === 'model' ? 'local AI' : kind === 'map' ? 'map' : 'address search';   // the noted file is for the start button, not for a library zip
        const by = !mapMissing() && $('#start').textContent ? `“${$('#start').textContent}”` : `${cur() ? 'the button above' : '“Download and install”'}, once your state is chosen`;
        n.textContent = `The ${what} file will be used by ${by}, with nothing to download for it. A library zip is installed without it.`;
        return;
      }
      S.job = r; go(r.state === 'done' ? 'done' : 'job'); poll();
    } catch (e) {
      if (btn) btn.disabled = false;
      const n = $('#haveNote'); n.hidden = false; n.textContent = e.message;
    }
  }
  async function start() {
    if (mapMissing()) { main.querySelector('.s-checks input:not(:disabled)')?.focus(); return }
    const b = $('#start'); b.disabled = true;
    const body = { pack: !isCustom() && packNeedsInstall(packById(choice.pack)) ? choice.pack : null, ai: !!choice.ai && aiFits() && !(cur() || {}).model, maps: [...ticked()].sort(), folder };
    if (isCustom()) body.custom = { groups: [...pick.groups], add: [...pick.add], remove: [...pick.remove] };
    const r = await call('start', body).catch(e => ({ error: e.message }));
    if (r && r.need_bytes) { shortfall = r; summary(); return }
    if (r && r.removed) { S = await call('state').catch(() => S); choice.states = null; note = 'Street-address search was removed for ' + listNames(r.removed) + '.'; noteOk = true; view = 'manage'; manageView(); return }
    if (!r || r.error) { b.disabled = false; const n = $('#haveNote'); n.hidden = false; n.textContent = (r && r.error) || 'Setup could not start.'; return }
    S.job = r; go('job'); poll();
  }

  /* ---- a model server on this computer (#78): Ollama, llama.cpp. Asked only when the person presses List models. */
  const srv = { open: false, address: '', models: null, note: '', ok: false, heading: false };
  function serverBox() {
    const ms = S.model_server, firstRun = !cur();
    const after = firstRun ? ' Used once setup is done.' : '';
    const note = srv.note ? `<p class="s-note${srv.ok ? ' ok' : ''}" id="srvNote" role="status">${esc(srv.note)}</p>` : '';
    const head = (small, key) => `<div class="s-row">${ico('ai', 's-ri')}<span><b${i18n('setup.modelServer')}>Model server on this computer</b><small${key ? i18n(key) : ''}>${small}</small></span>`;
    // First-run Setup shows only a link until the person opens the chooser or has chosen a server.
    if (firstRun && !ms && !srv.open) return `<button class="s-link" id="srvOpen">${ico('ai')}<span${i18n('setup.useModelServer')}>Use a model server on this computer</span></button>${note}`;
    const h2 = firstRun && srv.heading ? `<h2${i18n('setup.localAi')}>Local AI</h2>` : '';
    return h2 + serverRow(ms, head, after, note);
  }
  function serverRow(ms, head, after, note) {
    if (!srv.open) return ms
      ? `<div class="s-have">${head(`${esc(ms.model)} at ${esc(ms.address)} · answers instead of the local AI.${after}`)}
          <span class="s-confirm"><button class="btn plain" id="srvOpen">Change</button><button class="btn plain" id="srvStop">Stop using</button></span></div></div>${note}`
      : `<div class="s-have">${head('Use a model you already run with Ollama or llama.cpp, instead of the local AI.', 'setup.modelServerAbout')}
          <button class="btn plain" id="srvOpen"${i18n('setup.choose')}>Choose…</button></div></div>${note}`;
    const opts = (srv.models || []).map(m => `<option${ms && ms.model === m ? ' selected' : ''}>${esc(m)}</option>`).join('');
    return `<div class="s-have s-srv">${head(`Lastbook asks only this computer, and only when you press List models.${after}`)}</div>
        <div class="s-srv-in">
          <label class="s-maplabel" for="srvAddr">Address</label>
          <input id="srvAddr" class="s-select" inputmode="url" autocomplete="off" spellcheck="false" placeholder="127.0.0.1:11434" value="${esc(srv.address)}" aria-describedby="srvHint">
          <p class="s-hint" id="srvHint">Ollama uses port 11434, llama.cpp port 8080. A server that needs a key does not work yet.</p>
          ${opts ? `<label class="s-maplabel" for="srvModel">Model</label><select id="srvModel" class="s-select">${opts}</select>` : ''}
          <div class="s-go left">${opts ? '<button class="btn" id="srvUse">Use this model</button><button class="btn plain" id="srvList">List again</button>' : '<button class="btn" id="srvList">List models</button>'}
            <button class="s-link" id="srvCancel">Cancel</button></div>
        </div></div>${note}`;
  }
  function renderServer(focus) {
    const slot = $('#srvSlot'); if (!slot) return;
    slot.innerHTML = serverBox();
    tr(slot);
    const say = (text, ok) => { srv.note = text; srv.ok = !!ok };
    const addr = () => { srv.address = ($('#srvAddr') || {}).value || srv.address; return srv.address };
    if ($('#srvOpen')) $('#srvOpen').onclick = () => { srv.open = true; srv.models = null; say(''); srv.address = srv.address || (S.model_server || {}).address || ''; renderServer('#srvAddr') };
    if ($('#srvCancel')) $('#srvCancel').onclick = () => { srv.open = false; say(''); renderServer('#srvOpen') };
    if ($('#srvAddr')) $('#srvAddr').onkeydown = e => { if (e.key === 'Enter') $('#srvList').click() };
    if ($('#srvList')) $('#srvList').onclick = async () => {
      $('#srvList').disabled = true;
      const r = await call('server-models', { address: addr() }).catch(e => ({ error: e.message }));
      srv.models = r && r.models || null;
      say(r && r.error ? r.error : `${r.models.length === 1 ? 'One model' : r.models.length + ' models'} at ${r.address}.`, !(r && r.error));
      renderServer(srv.models ? '#srvModel' : '#srvAddr');
    };
    if ($('#srvUse')) $('#srvUse').onclick = async () => {
      $('#srvUse').disabled = true;
      const model = $('#srvModel').value;
      const r = await call('use-server', { address: addr(), model }).catch(e => ({ error: e.message }));
      if (r && r.error) { say(r.error); renderServer('#srvAddr'); return }
      S.model_server = r.model_server; srv.open = false; srv.models = null;
      say(cur() ? `Chat now answers with ${model}.` : `Chat will answer with ${model} once setup is done.`, true);
      renderServer('#srvNote');
    };
    if ($('#srvStop')) $('#srvStop').onclick = async () => {
      const r = await call('stop-server', {}).catch(e => ({ error: e.message }));
      if (r && r.error) { say(r.error); renderServer('#srvNote'); return }
      S.model_server = null;
      say(cur() && model() && cur().model ? 'Chat answers with the local AI again.' : 'The model server is no longer used.', true);
      renderServer('#srvNote');
    };
    const f = focus && $(focus); if (f) { if (focus === '#srvNote') f.tabIndex = -1; f.focus() }
  }

  /* ---- manage */
  // #362: files of this library whose contents are only in iCloud do not open offline. The engine counts them from metadata alone.
  function cloudNote(c) {
    const k = c.cloud_only;
    if (!k || !(k.files || k.folders)) return '';
    const n = (count, one) => `${count.toLocaleString()} ${one}${count === 1 ? '' : 's'}`;
    const what = [k.files ? n(k.files, 'file') : '', k.folders ? n(k.folders, 'folder') : ''].filter(Boolean).join(' and ');
    const one = k.files + k.folders === 1;
    return `<p class="s-note" role="status"><b>${what} of this library ${one ? 'is' : 'are'} only in iCloud${k.bytes ? ` (${size(k.bytes)})` : ''}.</b>
      ${one ? 'It' : 'They'} will not open without internet. Move the LastbookData folder out of iCloud Drive, or in Finder choose Keep Downloaded for it (macOS 15 or later).
      <br><small>For example: ${k.examples.map(esc).join(', ')}</small></p>`;
  }

  // Ask again only while the engine is still counting. Windows and Linux never count (cloud_counting false), so no timer starts
  // there. Every redraw of Manage calls this; a timer already waiting is not doubled.
  function cloudPoll(c) {
    if (c.folder !== cloudFor) { cloudFor = c.folder; cloudPolls = 0 }
    if (!c.cloud_counting || cloudT || cloudPolls >= CLOUD_POLLS) return;
    cloudPolls++;
    cloudT = setTimeout(async () => {
      cloudT = null;
      if (view !== 'manage') return;
      S = await call('state').catch(() => S);
      const k = cur() || {}, n = k.cloud_only;
      if (view === 'manage' && (k.cloud_counting || (n && (n.files || n.folders)))) manageView();   // redrawn only to show the note, or to ask again
    }, CLOUD_POLL_MS);
  }

  function manageView() {
    const c = cur(), p = packById(c.pack), m = model(), mine = c.pack === 'custom';
    const libraryUpdate = p && p.available !== false && packNeedsInstall(p);
    const o = [].concat(c.old || [])[0], old = o ? (typeof o === 'string' ? { path: o } : o) : null;   // the engine lists the paths it moved aside
    const larger = packs().filter(x => (x.installed_bytes || 0) > ((p && p.installed_bytes) || 0));
    const bigger = larger.filter(x => x.available !== false), later = larger.find(x => x.available === false);
    main.innerHTML = `<h1 data-i18n="setup.settingsTitle">Library and local AI</h1>
      <div class="s-have">
        <div class="s-row">${ico('book', 's-ri')}<span><b${mine ? '' : i18n('setup.libraryOf', { library: p ? p.title : c.pack || 'Library' })}>${esc(p ? p.title : mine ? 'Custom' : c.pack || 'Library')} library</b><small>${libraryUpdate ? `<span${i18n('setup.updatedEdition')}>Updated edition available</span> · ` : p ? size(p.installed_bytes) + ' · ' : ''}${esc(home(c.folder))}</small></span>
          ${mine ? `<button class="btn" id="customCh">Change what it includes</button>` : libraryUpdate ? `<button class="btn" id="libraryUpdate"${i18n('setup.updateLibrary', { library: p.title })}>Update ${esc(p.title)}</button>` : bigger.length ? `<button class="btn" id="upgrade">${ico('up')}<span${i18n('setup.getLibrary', { library: bigger[0].title })}>Get ${esc(bigger[0].title)}</span></button>` : later ? `<span class="s-badge later"${i18n('setup.comesLater', { library: later.title })}>${esc(later.title)} comes later</span>` : `<span class="s-badge here"${i18n('setup.largest')}>The largest</span>`}</div>
        ${m && m.available !== false ? `<div class="s-row">${ico('ai', 's-ri')}<span><b${i18n('setup.localAi')}>Local AI</b><small${c.model ? i18n('setup.aiHere', { size: size(m.size) }) : aiFits() ? i18n('setup.aiNotInstalled', { size: size(m.size) }) : ''}>${c.model ? 'On this computer · ' + size(m.size) : aiFits() ? 'Not installed · about ' + size(m.size) : esc((S.hardware.ai && S.hardware.ai.why) || 'Not for this computer.')}</small></span>
          ${c.model ? (!CAN.removeAi ? '' : confirmRemove ? `<span class="s-confirm"><button class="btn danger" id="rmYes"${i18n('setup.remove')}>Remove</button><button class="btn plain" id="rmNo"${i18n('setup.keep')}>Keep</button></span>` : `<button class="btn plain" id="rmAi"${i18n('setup.remove')}>Remove</button>`) : aiFits() ? `<button class="btn" id="addAi"${i18n('setup.add')}>Add</button>` : ''}</div>` : ''}
        ${maps().length ? (() => { const all = c.map === 'us', st = c.maps || [];
          return `<div class="s-row">${ico('map', 's-ri')}<span><b>${all ? 'Detailed maps: every state' : st.length ? `Detailed map${st.length > 1 ? 's' : ''}: ` + esc(listNames(st)) : 'Detailed map'}</b><small>${all || st.length ? 'Local streets, buildings and terrain' + ((c.address_indexes || []).length ? ' · address search for ' + esc(listNames(c.address_indexes)) : '') : 'None yet. Add one for your state.'}</small></span>
          <button class="btn plain" id="mapCh">Choose states</button></div>` })() : ''}
      </div>
      ${cloudNote(c)}
      <div id="srvSlot"></div>
      ${old ? `<div class="s-row s-old">${ico('folder', 's-ri')}<span><b${i18n('setup.oldLibrary')}>The old library is still here</b><small>${esc(home(old.path))}${old.bytes ? ' · ' + size(old.bytes) : ''}</small></span>${confirmOld ? `<span class="s-confirm"><span${i18n('setup.deleteForGood')}>Delete it for good?</span><button class="btn danger" id="oldYes"${i18n('setup.delete')}>Delete</button><button class="btn plain" id="oldNo"${i18n('setup.keep')}>Keep</button></span>` : `<button class="btn plain" id="rmOld">${ico('trash')}<span${i18n('setup.deleteOld')}>Delete it</span></button>`}</div>` : ''}
      ${computer()}
      ${CAN.repair && !mine ? `<div class="s-have"><div class="s-row">${ico('ok', 's-ri')}<span><b${i18n('setup.libraryCheck')}>Library check</b><small id="lastCheck"${c.checked && c.checked.at ? '' : i18n('setup.notChecked')}>${checkLine(c.checked)}</small></span><button class="btn plain" id="checkNow"${i18n('setup.checkNow')}>Check now</button></div></div>` : ''}
      <div class="s-have"><div class="s-row">${ico('folder', 's-ri')}<span><b data-i18n="setup.copyTitle">Copy for someone else</b><small${i18n('setup.copyAbout')}>Puts this library on a drive, with a START-HERE.txt, so someone can set up Lastbook with no internet. Nothing of yours is copied.</small></span><button class="btn plain" id="copyOut"${i18n('setup.copyToDrive')}>Copy to a drive…</button></div></div>
      <div class="s-go left">${CAN.repair && !mine ? `<button class="btn plain" id="repair">${ico('repair')}<span${i18n('setup.repair')}>Check and repair</span></button>` : ''}
        <button class="s-link" id="otherLib">${ico('folder')}<span${i18n('setup.otherLibrary')}>Open another library folder</span></button></div>
      ${mine ? '<p class="s-hint">Check and repair works for Small, Medium and All. To fetch a Custom library’s files again, change what it includes.</p>' : ''}
      <p class="s-note${noteOk ? ' ok' : ''}" id="haveNote"${note ? '' : ' hidden'}>${esc(note)}</p>
      ${U && U.supported ? `<h2${i18n('setup.appUpdates')}>App updates</h2>${updatesBox()}` : ''}`;
    wireUpdates();
    cloudPoll(c);
    $('#otherLib').onclick = () => haveLibrary(false, $('#otherLib'), { library: true });   // only another LastbookData, on a USB stick or another drive (#266)
    if ($('#libraryUpdate')) $('#libraryUpdate').onclick = () => { choice.pack = c.pack; choice.ai = !!c.model; go('choose') };
    if ($('#customCh')) $('#customCh').onclick = () => { choice.pack = 'custom'; choice.ai = !!c.model; choice.states = null; go('choose'); $('#customBox')?.scrollIntoView() };
    if ($('#upgrade')) $('#upgrade').onclick = () => { choice.pack = bigger[0].id; choice.ai = !!c.model; go('choose') };
    if ($('#mapCh')) $('#mapCh').onclick = () => { choice.pack = c.pack; choice.ai = !!c.model; choice.states = null; go('choose'); const m = $('#mapFind'); if (m) m.focus() };
    if ($('#addAi')) $('#addAi').onclick = () => { choice.pack = c.pack; choice.ai = true; go('choose') };
    if ($('#rmAi')) $('#rmAi').onclick = () => { confirmRemove = true; manageView(); $('#rmNo').focus() };
    if ($('#rmNo')) $('#rmNo').onclick = () => { confirmRemove = false; manageView(); $('#rmAi').focus() };
    if ($('#rmYes')) $('#rmYes').onclick = () => act('remove-ai', 'The local AI was removed.');   // the engine stops the AI first
    if ($('#rmOld')) $('#rmOld').onclick = () => { confirmOld = true; manageView(); $('#oldNo').focus() };
    if ($('#oldNo')) $('#oldNo').onclick = () => { confirmOld = false; manageView(); $('#rmOld').focus() };
    if ($('#oldYes')) $('#oldYes').onclick = () => act('delete-old', 'The old library is being deleted.', { path: old.path });
    if ($('#checkNow')) $('#checkNow').onclick = async () => {   // the Repair check alone: it downloads and changes nothing
      const r = await call('start', { check: true }).catch(e => ({ error: e.message }));
      if (!r || r.error) { note = (r && r.error) || 'The check could not start.'; manageView(); return }
      repair = null; S.job = r; go('job'); poll();
    };
    if ($('#copyOut')) $('#copyOut').onclick = async () => {   // #114: choose the drive, then say what will be copied before copying
      const r = await call('pick', {}).catch(() => null);
      if (!r || !r.path) { if (!r) { note = 'The picker could not open. Try again.'; manageView() } return }
      copyTo = r; go('copy');
    };
    if ($('#repair')) $('#repair').onclick = async () => {
      const r = await call('start', { repair: true, ai: !!c.model }).catch(e => ({ error: e.message }));
      if (!r || r.error) { note = (r && r.error) || 'Repair could not start.'; manageView(); return }
      repair = { fixed: false, sure: true }; S.job = r; go('job'); poll();
    };
    renderServer();
    tr(main);
  }
  /* ---- copy for someone else (#114): what goes onto the drive, and what does not */
  let copyTo = null;
  function copyView() {
    const c = cur() || {}, p = packById(c.pack), r = copyTo || {};
    const need = p && p.installed_bytes;
    main.innerHTML = `<h1 data-i18n="setup.copyTitle">Copy for someone else</h1>
      <p class="lead">Copy the ${esc(p ? p.title : 'Lastbook')} library${need ? ` (${size(need)})` : ''} to ${esc(r.disk || home(r.path || ''))}, with a START-HERE.txt that says how to set it up on another computer.</p>
      <div class="s-have"><div class="s-row">${ico('folder', 's-ri')}<span><b>${esc(home(r.path || ''))}</b><small>${r.free_bytes != null ? size(r.free_bytes) + ' free there' : ''}</small></span></div></div>
      <p class="s-note">Not copied: your settings, saved things, chats, notes, address search and the local AI. Only the library’s own files go onto the drive, and each is read back from the drive to make sure it arrived whole.</p>
      <p class="s-two"><button class="btn big" id="copyGo">Copy</button> <button class="btn big plain" id="copyBack">Back</button></p>
      <p class="s-note" id="haveNote"${note ? '' : ' hidden'}>${esc(note)}</p>`;
    $('#copyBack').onclick = () => go('manage');
    $('#copyGo').onclick = async () => {
      $('#copyGo').disabled = true;
      const x = await call('start', { copy_to: r.path }).catch(e => ({ error: e.message }));
      if (!x || x.error) { note = (x && x.error) || 'The copy could not start.'; copyView(); return }
      repair = null; S.job = x; go('job'); poll();
    };
    globalThis.LastbookI18n?.apply(main);
  }
  function copiedView() {
    const r = (S.job && S.job.result) || {};
    main.innerHTML = `<div class="s-done">${ico('ok', 's-big')}<h1>Copied</h1>
      <p class="lead">The drive now holds the library (${r.files || 0} files${r.bytes ? ', ' + size(r.bytes) : ''}, each read back and checked) and ${esc(r.start_here || 'START-HERE.txt')}, which says how to set it up on another computer.</p>
      <p class="s-note"><b>Eject the drive before you unplug it</b>, so the last files are written.</p>
      <button class="btn big" id="back">Back to Library and local AI</button></div>`;
    live.textContent = 'Copied.';
    S.job = null;
    $('#back').onclick = async () => { S = await call('state').catch(() => S); go('manage') };
  }
  // "Last checked 17 November 2026 · every file as published", from current.checked (Check now, or Repair's own check)
  function checkLine(ck) {
    if (!ck || !ck.at) return 'Not checked on this computer yet. Checking reads every file and downloads nothing.';
    const when = new Date(ck.at).toLocaleDateString(undefined, { day: 'numeric', month: 'long', year: 'numeric' });
    const ai = ck.model_ok === false, map = ck.map_ok === false, files = (ck.damaged || 0) - (ai ? 1 : 0) - (map ? 1 : 0);   // 'damaged' counts the AI file and the map too
    const what = ck.repaired ? `${ck.damaged} damaged or missing, repaired`
      : [files ? `${files} damaged or missing` : '', ai ? 'the local AI file did not match' : '', map ? 'the detailed map is damaged' : ''].filter(Boolean).join(' · ') || 'every file as published';
    return `Last checked ${esc(when)} · ${what}`;
  }
  async function act(path, done, body) {
    const r = await call(path, body || {}).catch(e => ({ error: e.status === 404 ? 'This Lastbook cannot do that yet.' : e.message }));
    confirmRemove = confirmOld = false;
    noteOk = !(r && r.error);
    if (r && r.error) note = r.error;
    else { note = done; S = await call('state').catch(() => S) }
    manageView();
    const n = $('#haveNote'); if (n) { n.tabIndex = -1; n.focus() }
  }

  /* ---- job */
  const STEPS = { pack: [['downloading', 'Download'], ['verifying', 'Check'], ['unpacking', 'Unpack'], ['activating', 'Finish']],
                  model: [['downloading', 'Download'], ['verifying', 'Check'], ['activating', 'Finish']] };
  STEPS.map = [['downloading', 'Download'], ['unpacking', 'Unpack']];   // the engine's map item: waiting, downloading, unpacking, done
  STEPS.addresses = STEPS.map;
  STEPS.mapset = [['activating', 'Combine']];   // the states put together into one map set, after their downloads
  STEPS.custom = [['downloading', 'Download'], ['activating', 'Finish']];   // files fetched from the All library, then its own catalog and search
  STEPS.check = [['verifying', 'Check']];   // Check now: every item is only read
  STEPS.copy = [['copying', 'Copy']];
  const WORD = { waiting: 'Waiting', downloading: 'Downloading', paused: 'Paused', verifying: 'Checking', unpacking: 'Unpacking', activating: 'Finishing', copying: 'Copying', done: 'Done', failed: 'Stopped' };
  const ACTIVE = new Set(['waiting', 'downloading', 'verifying', 'unpacking', 'activating', 'copying']);
  let shapeKey = '', lastAct = null;   // lastAct: the button just pressed, so focus lands on what replaced it

  function errorBox(j) {
    const e = j.error, code = errCode(e) || j.code, c = cur();
    const failedModel = (j.items || []).some(it => it.kind === 'model' && it.state === 'failed');
    const blockedModel = failedModel && (code === 'unreachable' || (code === 'network' && (j.items || []).some(it => it.kind === 'model' && it.state === 'failed' && !it.bytes_done)));
    const safe = c ? 'Your library is untouched and still works.' : 'Nothing else on this computer was changed.';
    const d = diskFor(j.folder || folder);
    const T = {
      found_mismatch: (() => {   // a file of the person's own that did not match: nothing was downloaded, and their file is left alone
        const f = String((e && e.file) || ''), name = f.split(/[\\/]/).pop() || 'file', at = f.split(/[\\/]/).slice(-2, -1)[0];
        return [`The ${esc(name)}${at ? ' in ' + esc(at) : ''} doesn’t match the published file, so it was not used.`, 'It was left as it is. Download it instead?', 'download'];
      })(),
      no_space: j.copy ? ['The drive is full.', 'What was copied is kept. Free some space on it, then retry.', 'retry'] : [`Not enough room on ${esc(diskName(d))}${e && e.need_bytes ? `: this needs ${size(e.need_bytes)}, and ${size(e.free_bytes)} is free` : ''}.`, 'Free some space, then retry, or go back and choose less.', 'retry'],
      network: blockedModel
        ? ['This network could not reach the local AI download server.', 'What is downloaded is kept. Retry, or choose the published AI model file downloaded another way.', 'retry']
        : ['The internet connection dropped.', 'What is downloaded is kept. Retry when you are online again.', 'retry'],
      unreachable: [`Lastbook can’t reach ${esc((e && e.host) || 'the download server')}.`,   // the host never answered this download (#254)
        'It may be down for a while; if other websites open on this computer, this network may also be blocking it. Retry later, or download the file below on another network or computer, '
        + (blockedModel ? 'then choose it here.' : 'then choose it with Choose again and “Choose a library zip or AI model file”.'), 'retry'],
      server: ['The download server stayed busy.', 'Your internet connection is fine, and what is downloaded is kept. Retry in a while.', 'retry'],
      checksum: ['The download came out damaged twice, so it was not used.', 'Retry to download it once more.', 'retry'],
      unpack: ['Unpacking did not finish.', 'Check there is room on the disk, then retry.', 'retry'],
      activate: ['The new library is ready but could not be switched in.', 'Retry, or close Lastbook and open it again.', 'retry'],
      check: ['The check stopped.', esc(errText(e) || 'A file could not be read.') + ' Nothing was changed or downloaded.', 'retry'],
      copy: ['The copy stopped.', esc(errText(e) || 'Copy again to the same place to carry on.'), 'retry'],
      cancelled: j.check ? ['The check was cancelled.', 'Nothing was changed or downloaded.', 'back'] : j.copy ? ['The copy was cancelled.', 'What was copied is still on the drive: copy again to the same place to carry on.', 'back'] : ['The download was cancelled.', 'Start again when you are ready.', 'back'],
    }[code] || [esc(errText(e) || 'Something went wrong.'), 'Retry, or go back and choose again.', 'retry'];
    return `<div class="s-err" role="alert">${ico('warn')}<div><b>${T[0]}</b><p>${T[1]}${code === 'found_mismatch' && !c ? '' : ' ' + safe}</p>
      ${code === 'unreachable' && e && e.name ? facts(e) : ''}
      <p class="s-acts">${T[2] === 'retry' ? `<button class="btn" data-act="retry">${ico('retry')}Retry</button>` : T[2] === 'download' ? `<button class="btn" data-act="retry">${ico('down')}Download it</button>` : ''}${blockedModel ? '<button class="btn plain" data-act="model-file">Choose AI model file</button>' : ''}<button class="btn ${T[2] === 'back' ? '' : 'plain'}" data-act="back">Choose again</button></p>${blockedModel ? '<p class="s-note" id="haveNote" role="status" hidden></p>' : ''}</div></div>`;
  }
  /* the published file a download could not reach, to fetch elsewhere and check by hand: name, exact size, address, SHA-256 */
  function facts(e) {
    const row = (k, v) => `<dt>${k}</dt><dd>${v}</dd>`;
    return `<dl class="s-facts">${row('File', `<code>${esc(e.name)}</code>`)}${e.size ? row('Size', `${size(e.size)} (${esc(Number(e.size).toLocaleString('en-US'))} bytes)`) : ''}${e.url ? row('Address', `<code>${esc(e.url)}</code>`) : ''}${e.sha256 ? row('SHA-256', `<code>${esc(e.sha256)}</code>`) : ''}</dl>`;
  }
  function itemHTML(it, j) {
    const FAILED_AT = { checksum: 'verifying', found_mismatch: 'verifying', unpack: 'unpacking', activate: 'activating' };
    const steps = j.check ? STEPS.check : STEPS[it.kind] || STEPS.pack;
    const st = it.state === 'paused' && noDownload(it) ? (it.paused_from && it.paused_from !== 'downloading' ? it.paused_from : 'verifying')
      : it.state === 'paused' || it.state === 'waiting' ? 'downloading' : it.state === 'failed' ? FAILED_AT[errCode(it.error) || errCode(j.error)] || 'downloading' : it.state;
    const at = it.state === 'done' ? steps.length : (it.state === 'waiting' || it.state === 'paused') && !it.bytes_done && (!noDownload(it) || it.state === 'waiting') ? -1 : Math.max(0, steps.findIndex(s => s[0] === st));
    const busy = it.state === 'activating' || (['verifying', 'unpacking'].includes(it.state) && !it.bytes_total);   // the check and the unpacking count their bytes
    return `<div class="s-item${it.state === 'failed' ? ' bad' : ''}${it.state === 'done' ? ' ok' : ''}" data-item="${esc(it.id)}" data-kind="${esc(it.kind)}">
      <div class="s-item-h">${ico(it.kind === 'model' ? 'ai' : it.kind === 'map' || it.kind === 'mapset' ? 'map' : it.kind === 'copy' ? 'folder' : 'book', 's-ri')}<b>${esc(itemTitle(it))}</b><span class="s-state" data-f="word">${it.state === 'done' ? ico('ok') : ''}${Object.hasOwn(WORD, it.state) ? WORD[it.state] : ''}</span></div>
      <div class="s-bar new${busy && j.state !== 'paused' ? ' busy' : ''}" role="progressbar" aria-label="${esc(it.title)}" aria-valuemin="0" aria-valuemax="100" data-f="bar"><i></i></div>
      <p class="s-line" data-f="line"></p>
      <ol class="s-steps" aria-label="Steps">${steps.map((s, i) => `<li class="${i < at ? 'done' : i === at && it.state !== 'failed' ? 'now' : i === at ? 'stop' : ''}">${s[1]}</li>`).join('')}</ol>
    </div>`;
  }
  const itemTitle = it => it.kind === 'model' ? 'Local AI' : it.kind === 'map' ? `${(mapById(it.id) || it).title || it.id} map` : it.kind === 'addresses' || it.kind === 'mapset' ? it.title : it.id === 'library' || it.id === 'repair' || /library/i.test(it.title) ? it.title : it.title + ' library';
  /* an item that needs nothing from the internet: the person's own file, or one stopped after its download was complete.
     source and paused_from come from the engine (docs/SETUP-API.md); without them, a complete download still counts */
  const noDownload = it => it.kind === 'mapset' || it.source === 'found' || (!!it.paused_from && it.paused_from !== 'downloading') || (it.bytes_total > 0 && it.bytes_done >= it.bytes_total);
  const STOPPED = { verifying: 'Checking stopped', unpacking: 'Unpacking stopped', activating: 'Finishing stopped' };
  const above = it => { const items = (S.job && S.job.items) || [], i = items.findIndex(x => x.id === it.id && x.kind === it.kind); return items.slice(0, Math.max(i, 0)) };
  const behind = it => above(it).some(x => x.state !== 'done' && !noDownload(x));   // a download waits for the downloads above it
  const afterAbove = it => above(it).some(x => x.state !== 'done');                // a file already here waits for everything above it
  const checkOnly = it => noDownload(it) || (!!(S.job && S.job.repair) && it.kind === 'pack' && !(repair && repair.fixed));   // a repair checks the open library before it fetches anything
  const fetching = j => ['downloading', 'unpacking'].includes(j.state) || j.items.some(i => ['downloading', 'unpacking'].includes(i.state) || ['downloading', 'unpacking'].includes(i.paused_from));
  /* a page opened again during a repair learns it from the engine's job (repair: true). It is sure of what the done screen says
     only if nothing could have been fetched before it looked. fixed stays true once a download is seen */
  function syncRepair(j) {
    if (!j || j.check) return;      // a Check now never fetches: it is no repair
    if (!repair && j.repair) { const f = fetching(j); repair = { fixed: f, sure: f || j.items.every(i => i.state === 'waiting' || i.state === 'verifying') } }
    else if (repair && fetching(j)) repair.fixed = true;
  }
  function fillItem(el, it) {
    const pct = it.bytes_total ? Math.min(100, it.bytes_done / it.bytes_total * 100) : it.state === 'done' ? 100 : 0;
    const bar = el.querySelector('[data-f=bar]'), line = el.querySelector('[data-f=line]');
    const showPct = !bar.classList.contains('busy');
    bar.firstChild.style.width = (showPct ? pct : 100) + '%';
    if (showPct) bar.setAttribute('aria-valuenow', Math.round(pct)); else bar.removeAttribute('aria-valuenow');
    let t = '';
    if (it.state === 'done') t = it.bytes_total ? size(it.bytes_total) : '';
    else if (it.state === 'downloading') t = [`${size(it.bytes_done)} of ${size(it.bytes_total)}`, it.retry_in_s ? retryIn(it.retry_in_s) : rate(it.rate_bps), eta(it.eta_s)].filter(Boolean).join(' · ');
    else if (it.kind === 'copy' && it.state === 'waiting') t = it.bytes_total ? `${size(it.bytes_total)} to copy` : '';   // a copy's lines come before a download's: it downloads nothing
    else if (it.kind === 'copy' && (it.state === 'copying' || it.state === 'paused' || it.state === 'failed')) t = [`${size(it.bytes_done)} of ${size(it.bytes_total)} copied and checked`, it.state === 'copying' ? rate(it.rate_bps) : '', it.state === 'copying' ? eta(it.eta_s) : ''].filter(Boolean).join(' · ');
    else if (it.state === 'paused' && noDownload(it)) t = `${STOPPED[it.paused_from] || 'Stopped'}${it.paused_from === 'unpacking' && it.bytes_done && it.bytes_total ? ` at ${size(it.bytes_done)} of ${size(it.bytes_total)}` : ''}. Nothing to download.`;
    else if (it.kind === 'mapset' && (it.state === 'waiting' || it.state === 'paused')) t = 'After the maps above are downloaded';
    else if (S.job && S.job.check && !it.bytes_done && (it.state === 'waiting' || it.state === 'paused')) t = it.bytes_total ? `Already on this computer: ${size(it.bytes_total)} to check${afterAbove(it) ? ', after the one above' : ''}` : '';
    else if (it.state === 'waiting' && !it.bytes_done && checkOnly(it)) t = it.bytes_total ? `Already on this computer: ${size(it.bytes_total)} to check${afterAbove(it) ? ', after the one above' : ''}` : '';
    else if ((it.state === 'waiting' || it.state === 'paused') && !it.bytes_done) t = it.bytes_total ? `${size(it.bytes_total)} to download${behind(it) ? ', after the one above' : ''}` : '';
 else if (it.state === 'paused' || it.state === 'waiting' || it.state === 'failed') t = it.bytes_total && it.bytes_done ? `${size(it.bytes_done)} of ${size(it.bytes_total)}` : '';
    else if (it.state === 'verifying') {
      /* a resumed download re-reads the part it already has while the job stays 'downloading'; a check of a whole item (a repair,
         or a file already here) sets the job to 'verifying' too. Only that whole check has a true time left */
      const resumed = !!(S.job && S.job.state === 'downloading'), whole = !resumed && (it.source === 'found' || !!(S.job && S.job.repair));
      t = !it.bytes_total ? 'Making sure every byte is right'
        : resumed ? `Checking what is already downloaded: ${size(it.bytes_done)} so far`
        : [`Checking: ${size(Math.min(it.bytes_done, it.bytes_total))} of ${size(it.bytes_total)}`, whole ? eta(it.eta_s) : ''].filter(Boolean).join(' · ');
    }
    else if (it.state === 'unpacking') t = it.bytes_total ? `Unpacking: ${size(it.bytes_done)} of ${size(it.bytes_total)}${it.eta_s != null ? ' · ' + eta(it.eta_s) : ''}` : 'Opening the files into the library folder';
    else if (it.state === 'activating') t = it.kind === 'custom' ? 'Writing the catalog and search index' : it.kind === 'mapset' ? 'Putting the state maps together' : it.kind === 'map' ? 'Switching to the new map' : 'Switching to the new library';
    line.textContent = t;
  }
  /* the job screen's heading. A Check now is known from the engine's job (check), so also after a restart */
  function jobHead(j) {
    return { paused: 'Paused', failed: errCode(j.error) === 'cancelled' ? 'Cancelled' : 'Stopped' }[j.state]
      || (j.copy ? 'Copying to the drive' : j.check ? 'Checking the library' : repair && !repair.fixed ? 'Checking the library' : repair ? 'Repairing' : 'Installing');
  }
  function jobView(j) {
    if (!j) { go(cur() ? 'manage' : 'choose'); return }
    if (j.state === 'done') { go('done'); return }
    if (cancelling || j.stopping) {   // the cancelled work has not stopped yet: nothing new can start until it has (#463 review)
      if (shapeKey !== 'stopping') {
        shapeKey = 'stopping';
        main.innerHTML = `<h1>Finishing cancellation…</h1><p class="lead" role="status">${j.copy ? 'Lastbook is stopping the copy.' : j.check ? 'Lastbook is stopping the check.' : 'Lastbook is stopping the download and clearing its files.'} You can choose again once it has stopped.</p>`;
        if (!languageHasFocus()) { const h = main.querySelector('h1'); h.tabIndex = -1; h.focus({ preventScroll: true }) }
        live.textContent = 'Finishing cancellation…';
      }
      return;
    }
    syncRepair(j);
    const key = j.state + '|' + errCode(j.error) + '|' + confirmCancel + '|' + j.items.map(i => i.kind + ':' + i.id + ':' + i.state).join(',');
    const head = jobHead(j);
    if (key !== shapeKey) {
      const had = lastAct || (document.activeElement && document.activeElement.dataset ? document.activeElement.dataset.act : null);
      lastAct = null;
      const first = !shapeKey;
      shapeKey = key;
      const lead = jobLead(j);
      main.innerHTML = `<h1>${head}</h1>${lead ? `<p class="lead">${lead}</p>` : ''}
        ${j.state === 'failed' ? errorBox(j) : ''}
        <div class="s-items">${j.items.map(it => itemHTML(it, j)).join('')}</div>
        ${j.state === 'failed' ? '' : `<div class="s-go left">${confirmCancel
          ? `<span class="s-confirm"><span>${j.check ? 'Stop checking? Nothing is changed.' : j.copy ? 'Stop copying? What is copied stays on the drive.' : 'Stop and throw away the download?'}</span><button class="btn danger" data-act="cancel-yes">Stop</button><button class="btn plain" data-act="cancel-no">Keep going</button></span>`
          : jobControls(j)}</div>`}`;
      main.querySelectorAll('[data-act]').forEach(b => b.onclick = () => jobAct(b.dataset.act, b));
      const again = had && main.querySelector(`[data-act="${had}"]`) || (had && main.querySelector('[data-act]'));
      if (!languageHasFocus()) {
        if (again) again.focus();
        else if (first) { const h = main.querySelector('h1'); h.tabIndex = -1; h.focus({ preventScroll: true }) }
      }
      const s = j.state === 'failed' ? '' : head + (j.items.find(i => ACTIVE.has(i.state)) ? ': ' + WORD[j.items.find(i => ACTIVE.has(i.state)).state] + ' ' + j.items.find(i => ACTIVE.has(i.state)).title : '');
      if (s && live.textContent !== s) live.textContent = s;
    }
    const fresh = main.querySelectorAll('.s-bar.new');
    j.items.forEach(it => { const el = main.querySelector(`[data-item="${CSS.escape(it.id)}"][data-kind="${CSS.escape(it.kind)}"]`); if (el) fillItem(el, it) });
    if (fresh.length) { void main.offsetWidth; fresh.forEach(b => b.classList.remove('new')) }   // a new screen shows the bar where it is, without growing from nothing
  }
  /* The line under the heading. A copy has its own words first: it downloads nothing, and a copy paused at 100% (its last file
     read back, not yet finished) is not "stopped when Lastbook closed" (#204 review). */
  function jobLead(j) {
    if (j.state === 'failed') return '';
    if (j.copy) return j.state === 'paused' ? 'What is copied is kept. Resume when you are ready. If Lastbook closes, copy again to the same place to carry on.'
      : 'You can keep using this computer. If Lastbook closes, copy again to the same place to carry on.';
    if (j.check) return j.state === 'paused' ? 'Nothing was downloaded or changed. Resume to check again from the start, even after closing Lastbook.'
      : 'You can keep using this computer. Checking reads every file and downloads nothing.';
    const quiet = j.state === 'paused' && j.items.filter(i => i.state === 'paused').every(noDownload);
    return quiet ? 'Stopped when Lastbook closed. Resume to finish; nothing needs downloading.'
      : j.state === 'paused' ? 'What is downloaded is kept. Resume when you are ready, even after closing Lastbook.'
      : 'You can keep using this computer. Closing Lastbook pauses it.';
  }
  /* Resume when paused; Pause while it downloads, waits, or copies (a copy pauses between chunks, as a download does) */
  function jobControls(j) {
    return `${j.state === 'paused' ? `<button class="btn" data-act="resume">${ico('play')}Resume</button>` : (j.state === 'downloading' || j.state === 'copying' || (j.state === 'waiting' && !j.repair)) ? `<button class="btn plain" data-act="pause">${ico('pause')}Pause</button>` : ''}
             <button class="btn plain" data-act="cancel">${ico('x')}Cancel</button>`;
  }
  async function jobAct(a, b) {
    if (a === 'model-file') { await haveLibrary(true, b); return }
    if (a === 'back') { S = await call('state').catch(() => S); S.job = null; shortfall = null; go('choose'); return }   // fresh: found[] may now mark a file as not matching
    if (a === 'cancel') { confirmCancel = true; jobView(S.job); main.querySelector('[data-act="cancel-no"]').focus(); return }
    if (a === 'cancel-no') { confirmCancel = false; jobView(S.job); return }
    if (a === 'cancel-yes') { confirmCancel = false; a = 'cancel' }
    b.disabled = true; lastAct = a;
    if (a === 'cancel') { cancelling = true; clearTimeout(pollT); jobView(S.job) }   // "Finishing cancellation…" from the click: cancel waits for the work to stop
    let ok = false;
    try {
      const j = await call(a, {});
      if (j && j.items) { S.job = j; ok = true }
      else if (j && j.code === 'busy') { const k = await call('job'); if (k && k.items) S.job = k }   // the job as it is now, to show and poll
    } catch { }
    cancelling = false;
    if (a === 'cancel' && ok && !S.job.stopping) { await cancelled(); return }   // a refused cancel stays on the job, which still runs
    jobView(S.job);
    poll();
  }
  /* the "Finishing cancellation…" screen is up and the engine now says the work has stopped */
  function wasStopping(j) { return shapeKey === 'stopping' && j && !j.stopping && j.state === 'failed' && errCode(j.error) === 'cancelled' }
  /* back to Setup once the cancelled work has stopped */
  async function cancelled() {
    const was = S.job && S.job.copy, wasCheck = S.job && S.job.check;
    S = await call('state').catch(() => S); S.job = null; go(cur() ? 'manage' : 'choose');
    live.textContent = wasCheck ? 'The check was stopped. Nothing was changed.' : was ? 'The copy was stopped. What was copied is on the drive.' : 'The download was cancelled.';
  }
  function poll() {
    clearTimeout(pollT);
    if (!S.job || !(ACTIVE.has(S.job.state) || S.job.stopping)) return;
    pollT = setTimeout(async () => {
      try { const j = await call('job'); if (j) S.job = j } catch { pollT = setTimeout(poll, 3000); return }
      if (view !== 'job' || cancelling) return;
      if (S.job && S.job.state === 'done') { go('done'); return }
      if (wasStopping(S.job)) { await cancelled(); return }
      jobView(S.job);
      poll();
    }, 1000);
  }

  /* ---- done */
  function doneView() {
    if (S.job && S.job.copy) return copiedView();
    if (S.job && S.job.check) return checkedView();
    syncRepair(S.job);
    const j = S.job || { items: [] }, r = j.result;   // the engine's result says what a repair did; without one, what this page saw
    const fixed = repair && (r ? !!r.repaired : repair.fixed), checked = repair && !fixed, unsure = checked && !r && !repair.sure;   // unsure: opened again late in a repair
    const got = j.items.filter(i => i.id !== 'repair' && i.id !== 'library').map(i => esc(itemTitle(i))).join(', ').replace(/, ([^,]*)$/, ' and $1');
    main.innerHTML = `<div class="s-done">${ico('ok', 's-big')}<h1>${unsure ? 'Checked' : checked ? 'All good' : fixed ? 'Repaired' : 'Ready'}</h1>
      <p class="lead">${unsure ? 'The library was checked and is complete. Anything that was damaged was downloaded again.' : checked ? 'The library was checked and is complete.' : fixed ? repairedWords(r || {}) : got ? `Installed: ${got}.` : j.items.some(i => i.id === 'library') ? 'The library you chose is ready to open.' : 'The library is installed.'}</p>
      <button class="btn big" id="open">Open the library</button><p class="s-note" id="openNote" hidden></p></div>`;
    live.textContent = checked ? 'The library was checked.' : fixed ? 'Repaired. Ready to open.' : 'Installed. Ready to open.';
    $('#open').onclick = async () => {
      const b = $('#open'); b.disabled = true; b.textContent = 'Opening your library…';
      const r = await call('finish', {}).catch(e => ({ error: e.message }));   // on {ok} the app relaunches itself into the library
      if (!r || r.error) { b.disabled = false; b.textContent = 'Open the library'; const n = $('#openNote'); n.hidden = false; n.textContent = (r && r.error) || 'The library did not open. Try again.' }
      else { live.textContent = 'Opening your library…'; if (!IN_WINDOW) reopen() }
    };
  }

  /* the web service restarts into the new library: open it once the server answers again (the app's window does this itself) */
  function reopen() {
    const again = () => setTimeout(() => fetch('/api/setup/state', { cache: 'no-store' })
      .then(r => r.ok ? r.json() : Promise.reject())
      .then(st => st.mode === 'manage' ? location.replace('/') : again(), again), 2000);
    again();
  }

  /* what Repair did: the whole library downloaded again (the damaged copy kept aside), the AI file replaced, the map fetched again */
  function repairedWords(r) {
    const ai = r.model_ok === false, map = r.map_ok === false, lib = r.pack_replaced != null ? !!r.pack_replaced : (r.damaged || 0) - ai - map > 0;
    const said = [lib ? 'The library was downloaded again, because some of its files were damaged. The damaged copy is kept aside; you can delete it in Library and local AI.' : '',
                  ai ? (lib ? 'The local AI file was downloaded again too.' : 'The local AI file was damaged, so it was downloaded again and put in its place.') : '',
                  map ? 'The detailed map was downloaded again.' : ''].filter(Boolean).join(' ');
    return said || 'A damaged part was downloaded again.';
  }
  /* ---- Check now: what the check found. Nothing was downloaded or changed; Repair is the person's choice */
  /* what Repair would do for what the check found: a damaged library file means the whole library again; the AI file is replaced in place */
  function repairOffer(bad, ai, map) {
    const does = [bad ? 'downloads the whole library again and keeps the damaged copy aside' : '', ai ? 'downloads the local AI file again and puts it in place of this one' : '',
                  map ? 'downloads the detailed map again' : ''].filter(Boolean);
    return does.length ? `Repair ${does.join(', and ').replace(/, and ([^,]*), and /, ', $1, and ')}.` : '';
  }
  function checkedView() {
    const r = (S.job && S.job.result) || {}, ai = r.model_ok === false, map = r.map_ok === false, bad = (r.damaged || 0) - (ai ? 1 : 0) - (map ? 1 : 0);   // library files; the AI file and the map apart
    const what = [bad ? `${bad} ${bad === 1 ? 'file is' : 'files are'} damaged or missing` : '', ai ? 'the local AI file does not match its published copy' : '', map ? 'the detailed map is damaged' : ''].filter(Boolean).join(', and ');
    main.innerHTML = bad || ai || map
      ? `<div class="s-done">${ico('warn', 's-big')}<h1>Something needs repair</h1>
        <p class="lead">${esc(what[0].toUpperCase() + what.slice(1))}. Nothing was changed or downloaded. ${repairOffer(bad, ai, map)}</p>
        <p class="s-two"><button class="btn big" id="doRepair">${ico('repair')}Repair</button> <button class="btn big plain" id="back">Not now</button></p></div>`
      : `<div class="s-done">${ico('ok', 's-big')}<h1>All good</h1><p class="lead">Every file matches the published library. Nothing was downloaded.</p>
        <button class="btn big" id="back">Back to Library and local AI</button></div>`;
    live.textContent = bad || ai || map ? 'The check found damage.' : 'The library was checked. All good.';
    repair = null;
    S.job = null;
    call('state').then(x => { S = x }).catch(() => { });   // the new "Last checked" date
    $('#back').onclick = async () => { S = await call('state').catch(() => S); go('manage') };
    if ($('#doRepair')) $('#doRepair').onclick = async () => {
      const x = await call('start', { repair: true, ai: !!(S.current && S.current.model) }).catch(e => ({ error: e.message }));
      if (!x || x.error) { note = (x && x.error) || 'Repair could not start.'; go('manage'); return }
      repair = { fixed: false, sure: true }; S.job = x; go('job'); poll();
    };
  }

  /* keyboard: Escape closes a question that is open */
  addEventListener('keydown', e => {
    if (e.key !== 'Escape' || languageHasFocus()) return;
    if (confirmCancel) { confirmCancel = false; jobView(S.job); const b = main.querySelector('[data-act="cancel"]'); if (b) b.focus() }
    else if (confirmRemove || confirmOld) { const f = confirmRemove ? '#rmAi' : '#rmOld'; confirmRemove = confirmOld = false; manageView(); $(f).focus() }
  });
  /* the window comes back to the front: the job may have moved on, or a restart paused it */
  addEventListener('focus', () => { if (view === 'job') call('job').then(j => { if (!j || view !== 'job' || cancelling) return; S.job = j; if (wasStopping(j)) { cancelled(); return } jobView(j); poll() }).catch(() => { }) });

  load().then(() => { if (view === 'job') poll() });
})();
