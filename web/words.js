/* Word handling for topic search: split, fold and match words in any script, not just a-z.
   Loaded before app.js. No DOM, no network: app/tests/test_topic_search.py runs these same functions in Node. */
(function (root) {
  'use strict';

  // Scripts written without spaces between words. A word in one of these matches anywhere in the text, at any length.
  const NO_SPACES = /[\p{Script=Han}\p{Script=Hiragana}\p{Script=Katakana}\p{Script=Hangul}\p{Script=Thai}\p{Script=Lao}\p{Script=Khmer}\p{Script=Myanmar}]/u;
  // Accent marks on Latin letters, once a word is decomposed. Only Latin, the same as the library's FTS5 index (unicode61).
  const LATIN_MARKS = /(\p{Script=Latin})\p{M}+/gu;
  // Anything that isn't a letter, mark or digit separates words, as [^a-z0-9] did for a-z.
  const NOT_WORD = /[^\p{L}\p{M}\p{N}]+/u;

  // The key two texts are compared by. Display text is never changed.
  // Order: lower-case, decompose (NFKD), then remove marks. Decomposing before removing marks is the part that
  // matters: NFC "İ" is one character with no mark to remove, and lower-casing it afterwards gives "i" plus a
  // combining dot (U+0307), so "İstanbul" would miss "istanbul". NFKD also splits é into e + accent.
  // Final ς folds to σ and ß stays, as in FTS5. One deliberate difference: NFKD also folds full-width Latin
  // ("ｗａｔｅｒ", typed on Chinese and Japanese keyboards) to "water", which FTS5 keeps apart.
  function fold(s) {
    return String(s).toLowerCase().normalize('NFKD').replace(LATIN_MARKS, '$1').normalize('NFC').replace(/ς/g, 'σ');
  }

  // Intl.Segmenter is in WebView2, WKWebView (macOS 14+) and WebKitGTK; the fallback below covers older engines
  // and any engine whose constructor throws.
  let seg;   // made once; null where Intl.Segmenter is missing or unusable
  function segmenter() {
    if (seg === undefined) {
      try { seg = typeof Intl !== 'undefined' && Intl.Segmenter ? new Intl.Segmenter(undefined, { granularity: 'word' }) : null }
      catch (e) { seg = null }
    }
    return seg;
  }

  // Words of a text, folded. Segment first, then split each segment wherever there's no letter, mark or digit:
  // the segmenter keeps "water's", "first_aid" and "e.coli" whole, but here they split as they always have
  // (water + s, first + aid, e + coli), and ZWJ, ZWNJ and soft hyphens separate words, as in FTS5.
  // Folding comes after segmenting, so the segmenter sees the text as typed. Every segment is kept and that
  // split drops the spaces and punctuation, rather than trusting isWordLike: JavaScriptCore marks numbers
  // such as 112 as not word-like, V8 does not.
  // Without Intl.Segmenter that split is all there is: every script that uses spaces works, but a run of
  // Chinese or Thai stays one word.
  function splitWords(text) {
    const t = String(text), s = segmenter();
    const raw = s ? Array.from(s.segment(t), x => x.segment) : [t];
    const out = [];
    for (const w of raw) for (const part of w.split(NOT_WORD)) { const f = fold(part); if (f) out.push(f) }
    return out;
  }

  // Words worth searching for, counted in characters rather than UTF-16 units: words in scripts without spaces at
  // any length (水, 净化); two-letter words in scripts without case (आग, אש, دم); otherwise three or more, as before.
  function keep(w) {
    const n = Array.from(w).length;
    return NO_SPACES.test(w) || n > 2 || (n === 2 && /\p{L}/u.test(w) && !/\p{Ll}/u.test(w));
  }
  function queryWords(q, stop) {
    return splitWords(q).filter(w => keep(w) && !(stop && stop.has(w)));
  }

  // A test for one piece of text: does a query word start one of its words? For scripts without spaces,
  // is the word anywhere in it? No RegExp is built from what was typed.
  function matcher(text) {
    const words = splitWords(text), whole = fold(text);
    return w => NO_SPACES.test(w) ? whole.includes(w) : words.some(h => h.startsWith(w));
  }

  // Another form of the same English word: "tourniquets" and "tourniquet", "fainting" and "fainted", "choked" and
  // "choking". forms(w) is the word itself, then what is left when one common ending comes off: a plural -s, -es
  // (boxes, stitches) or -ies (batteries), and -ed or -ing, also with the dropped e put back (choking: choke) or a
  // doubled letter undone (stopped: stop). Two words are forms of each other when their lists share an entry.
  // Irregular forms (stung, frozen) are not covered.
  function forms(w) {
    const out = [w], add = (f, min) => { if (f.length >= min && !out.includes(f)) out.push(f) };
    const cut = end => w.endsWith(end) ? w.slice(0, -end.length) : null;
    let f;
    if ((f = cut('ies')) !== null) add(f + 'y', 4);
    else if ((f = cut('es')) !== null && /(?:s|x|z|ch|sh)$/.test(f)) add(f, 3);
    else if ((f = cut('s')) !== null && !f.endsWith('s')) add(f, 3);
    for (const end of ['ed', 'ing']) {
      if ((f = cut(end)) === null) continue;
      add(f, 4); add(f + 'e', 4);
      if (/([^aeiou])\1$/.test(f)) add(f.slice(0, -1), 4);
    }
    return out;
  }
  // A test for one piece of text: is a query word another form of one of its words? A form that is a stop word
  // doesn't count ("cans" is not "can"). Scripts without spaces have no such endings.
  function formMatcher(text) {
    const have = new Set(splitWords(text).flatMap(forms));
    return (w, stop) => !NO_SPACES.test(w) && forms(w).some(f => have.has(f) && !(stop && stop.has(f)));
  }

  // How much one search word counts in one piece of text (#333). A search word still matches the start of a guide
  // word, as before, but how much that counts depends on what follows it:
  //   - nothing, or only an ending (ENDINGS: burn/burns, cook/cooking, dry/drying, broke/broken, electric/electricity): 1;
  //   - a longer word the guide uses as a compound of it (JOINED: ash/ashfall, after/aftershocks, snake/snakebite): 1;
  //   - anything else (pain/paint, fall/fallout, rat/rattlesnake): half. A whole word elsewhere now outranks it, and
  //     a half-typed word ("freez", "gen", "shel") still finds its guide.
  // JOINED is the guide's prefix pairs reviewed by hand as "same" (#333). A guide word added later and not yet
  // reviewed counts half, as "anything else", until someone reviews it and adds it here; no test fails meanwhile.
  // PART is that half for the last word of the search (the one still being typed), PART_ANY for the others; the
  // prototype measured 0 to 1 for each and kept 0.5 for both (#333 benchmark). Two search words written as one guide
  // word count 1 each ("load shedding": loadshedding). Scripts without spaces match anywhere, as before. STEMS (off)
  // would also let a longer search word find a shorter guide word ("waters": water) on the first pass; off, that
  // stays with the second pass (word forms), as before.
  const PART = 0.5, PART_ANY = 0.5, STEMS = false, JOIN = true;
  const ENDINGS = new Set(['s', 'es', 'd', 'ed', 'n', 'en', 'ing', 'er', 'ers', 'y', 'ies', 'ion', 'ions', 'al', 'ity', 'ness']);
  // JOINED begin
  const JOINED = new Set([
    'access|accessible', 'accident|accidentally', 'after|aftershock', 'after|aftershocks', 'after|afterward',
    'after|afterwards', 'air|aircon', 'air|airtight', 'along|alongside', 'amp|ampere', 'anti|antibiotic',
    'anti|antibiotics', 'anti|antifreeze', 'any|anyone', 'any|anything', 'any|anywhere', 'appear|appearance',
    'ash|ashfall', 'assist|assistance', 'bad|badly', 'bag|bagged', 'bag|bagging', 'bath|bathroom', 'bed|bedbound',
    'bed|bedrooms', 'before|beforehand', 'bench|benchwork', 'bit|bite', 'bit|bitten', 'book|booklet',
    'breath|breathe', 'brok|broke', 'build|buildings', 'burn|burnt', 'care|carefully', 'care|caregiver',
    'care|caregivers', 'catch|catchments', 'cell|cellphone', 'charge|charger', 'charge|chargers',
    'check|checklist', 'check|checklists', 'child|childbirth', 'child|children', 'clinic|clinicians',
    'close|closest', 'cloud|cloudburst', 'colour|colourless', 'comfort|comfortable', 'common|commonly',
    'complete|completely', 'control|controller', 'control|controllers', 'crawl|crawlspace', 'cup|cupping',
    'cut|cutting', 'dangerous|dangerously', 'danger|dangerous', 'danger|dangerously', 'data|databases',
    'data|datasets', 'dead|deadly', 'demo|demonstrates', 'demo|demonstration', 'depend|dependent',
    'differ|difference', 'differ|differently', 'dig|digging', 'direct|directly', 'disinfect|disinfectant',
    'distill|distillation', 'door|doorway', 'doubt|doubtful', 'down|downhill', 'down|downstream', 'down|downwind',
    'drain|drainage', 'drive|driveway', 'electrical|electrically', 'electric|electrically', 'electric|electrician',
    'every|everyday', 'every|everyone', 'every|everything', 'fail|failure', 'fatal|fatalities',
    'fire|firefighters', 'fire|fireplace', 'firm|firmly', 'flood|floodwater', 'flood|floodwaters',
    'food|foodborne', 'free|freebirth', 'front|frontline', 'gas|gasoline', 'get|getting', 'girl|girlfriend',
    'girl|girlfriends', 'great|greatest', 'green|greenhouse', 'ground|groundwater', 'guide|guidebook',
    'guide|guideline', 'guide|guidelines', 'hail|hailstorms', 'hands|handsaw', 'hands|handsaws', 'hand|handbook',
    'hand|handsaw', 'hand|handsaws', 'hand|handtools', 'hand|handwashing', 'harm|harmful', 'harm|harmless',
    'hazard|hazardous', 'head|headache', 'health|healthily', 'heal|health', 'heal|healthily', 'heal|healthy',
    'heat|heatstroke', 'heat|heatwave', 'high|highly', 'hill|hillside', 'hill|hillsides', 'hot|hotlines',
    'hot|hotter', 'house|household', 'human|humanitarian', 'immediate|immediately', 'inspect|inspector',
    'isn|isnt', 'its|itself', 'lab|laboratory', 'land|landfall', 'land|landline', 'land|landmark',
    'land|landslide', 'land|landslides', 'large|larger', 'left|leftover', 'left|leftovers', 'let|letting',
    'life|lifespans', 'local|locally', 'low|lowered', 'low|lowering', 'low|lowest', 'machine|machinery',
    'main|mainly', 'makes|makeshift', 'make|maker', 'manage|management', 'manage|manager', 'manage|managers',
    'mean|meant', 'mesh|meshtastic', 'metal|metalwork', 'micro|microbes', 'micro|microhydropower',
    'micro|microwaves', 'midwife|midwifery', 'min|minute', 'min|minutes', 'mix|mixture', 'most|mostly',
    'mouth|mouthful', 'move|movement', 'mud|mudflow', 'mud|mudflows', 'mud|mudslide', 'near|nearby', 'near|nearly',
    'neighbor|neighborhood', 'neighbor|neighborhoods', 'news|newspapers', 'new|newborn', 'non|nonperishable',
    'normal|normally', 'north|northeast', 'north|northern', 'off|offline', 'open|openings', 'opt|optional',
    'other|otherwise', 'out|outage', 'out|outages', 'out|outbreak', 'out|outdated', 'out|outdoor', 'out|outdoors',
    'out|outflow', 'out|output', 'out|outrun', 'out|outside', 'over|overdose', 'over|overflows', 'over|overhead',
    'over|overheat', 'over|overheated', 'over|overloaded', 'over|overnight', 'over|overpass', 'over|overview',
    'over|overwhelm', 'over|overwhelmed', 'pack|package', 'pack|packages', 'pack|packaging', 'pack|packet',
    'pack|packets', 'panic|panicking', 'part|particle', 'part|particles', 'part|partly', 'person|personnel',
    'pest|pesticide', 'pest|pesticides', 'place|placement', 'plant|plantings', 'plan|planners', 'poison|poisonous',
    'post|postnatal', 'post|postpartum', 'power|powerbank', 'prepare|preparedness', 'prevent|preventive',
    'pre|precautions', 'pre|preeclampsia', 'pre|premature', 'pre|prenatal', 'pre|preparation', 'pre|prepare',
    'pre|prepared', 'pre|preparedness', 'pre|preparing', 'pre|prepper', 'pre|preterm', 'print|printable',
    'program|programme', 'protect|protective', 'provide|providers', 'pull|pulley', 'put|putting', 'quick|quickly',
    'quick|quicksand', 'quick|quickstart', 'radio|radiological', 'rain|rainwater', 'read|readings', 'real|really',
    'regular|regularly', 'repair|repairman', 'rescue|rescuers', 'resist|resistance', 'resist|resistant',
    'risk|riskier', 'rock|rockfall', 'roof|rooftop', 'roof|rooftops', 'room|roommate', 'room|roommates',
    'rub|rubbing', 'run|runaway', 'run|running', 'run|runoff', 'run|runout', 'safe|safely', 'safe|safest',
    'safe|safety', 'seal|sealable', 'search|searchable', 'second|secondary', 'serious|seriously', 'set|setting',
    'set|settings', 'set|setups', 'sharp|sharpening', 'sharp|sharpens', 'shore|shoreline', 'short|shortens',
    'shut|shutoff', 'shut|shutoffs', 'side|sideways', 'sign|signaling', 'sign|signalling', 'slid|slide',
    'slight|slightly', 'slow|slowly', 'snake|snakebite', 'snow|snowstorm', 'some|somebody', 'some|someone',
    'some|something', 'south|southern', 'special|specialist', 'stand|standby', 'stop|stopper', 'stove|stovetop',
    'strength|strengthening', 'sudden|suddenly', 'suit|suitable', 'sun|sunlight', 'sun|sunny', 'sun|sunstroke',
    'them|themselves', 'the|their', 'the|them', 'the|themselves', 'the|these', 'threat|threatening',
    'threat|threatens', 'thunder|thunderstorm', 'thunder|thunderstorms', 'tight|tightening', 'tool|toolkit',
    'tool|toolrooms', 'tooth|toothache', 'tooth|toothbrush', 'tooth|toothpaste', 'topo|topographic',
    'transport|transportation', 'trauma|traumatic', 'treat|treatment', 'trouble|troubleshooting',
    'typical|typically', 'unusual|unusually', 'use|useful', 'use|user', 'usual|usually', 'utilities|utilitiesman',
    'venom|venomous', 'walk|walkie', 'warm|warmth', 'wash|washroom', 'water|waterbeds', 'water|waterproof',
    'water|watersheds', 'water|waterways', 'when|whenever', 'wide|widely', 'wiki|wikibooks', 'wiki|wikipedia',
    'wild|wilderness', 'wild|wildfire', 'wild|wildfires', 'window|windowless', 'winds|windshield', 'wind|windlass',
    'wind|windshield', 'with|without', 'won|wont', 'wood|woodworking', 'works|workshop', 'works|workspace',
    'work|workbench', 'work|workshop', 'work|workspace', 'worse|worsening', 'your|yourself', 'you|your',
    'you|yourself'
  ]);
  // JOINED end
  function scorer(text) {
    const words = splitWords(text), whole = fold(text), have = new Set(words), stems = new Set(words.flatMap(forms));
    return (w, last, stop) => {
      if (NO_SPACES.test(w)) return whole.includes(w) ? 1 : 0;
      if (have.has(w) || (STEMS && forms(w).some(f => stems.has(f) && !(stop && stop.has(f))))) return 1;
      let part = 0;
      for (const h of words) if (h.startsWith(w)) {
        if (ENDINGS.has(h.slice(w.length)) || forms(h).includes(w) || JOINED.has(w + '|' + h)) return 1;
        part = last ? PART : PART_ANY;
      }
      return part;
    };
  }
  // Each search word's weight in one piece of text: words is the search's words, last the index of the one being
  // typed (-1 when the search ends in a word that was dropped).
  function weights(score, words, last, stop) {
    const one = (i, j) => JOIN && j >= 0 && j < words.length && score(words[Math.min(i, j)] + words[Math.max(i, j)], false, stop) === 1;
    return words.map((w, i) => Math.max(score(w, i === last, stop), one(i, i - 1) || one(i, i + 1) ? 1 : 0));
  }

  // Topic search, scored as before: a word found in a topic's title, short line or keywords counts 1,
  // a word found in one of its choices counts 1.5; topics within 60% of the best score, top 3.
  // A choice's "urgent" phrases ("not breathing") pick that choice for its topic whenever the search names one,
  // even if another choice matches more words ("fractured neck and not breathing"). They don't change the score.
  // Only a search that finds nothing at all ("tourniquets", "he is fainting") is tried again by word form, scored
  // the same way. A search that finds any guide gives exactly what it gave before.
  const cache = new WeakMap();   // topics are replaced, never edited in place
  const wordLists = list => (list || []).map(splitWords).filter(p => p.length);
  function topicMatchers(t) {
    let m = cache.get(t);
    if (!m) {
      const shown = (t.choices || []).filter(c => !c.goto);
      const hay = [t.title, t.short, ...(t.keywords || [])].join(' '), text = c => c.label + ' ' + (c.hint || '');
      m = { hay: scorer(hay), hayForm: formMatcher(hay),
            choices: shown.map(c => ({ c, has: scorer(text(c)), hasForm: formMatcher(text(c)) })),
            urgent: shown.filter(c => c.urgent).map(c => ({ c, phrases: c.urgent.map(splitWords).filter(p => p.length) })),
            phrases: shown.filter(c => c.phrases || c.weak).map(c => ({ c,
              phrases: wordLists(c.phrases), weak: wordLists(c.weak), who: wordLists(c.who),
              own: new Set(splitWords(text(c))),
              beside: new Set(splitWords([c.label, c.hint || '', ...(c.alongside || [])].join(' '))),
              context: wordLists(c.context), unless: wordLists(c.unless) })) };
      cache.set(t, m);
    }
    return m;
  }
  // Does a phrase's words appear in order, as whole words, among all the search's words (stop words included)?
  function names(all, p) {
    return all.some((_, i) => p.every((w, j) => all[i + j] === w));
  }
  // Everyday words that never stop a phrase from counting, besides the search's stop words: pronouns, helping verbs,
  // question words and filler ("my water broke what should we do"). Words like down, through and back are not here,
  // because they change what a phrase means ("baby coming down with a fever"); a choice lists the other meanings that
  // these words would let through in "unless" ("our water", "baby coming from"). Numbers pass too, alone or with a
  // unit ("5", "5mins", "38wks").
  const PLAIN = new Set((
    'mine myself yours yourself us ours ourselves herself he itself they them their theirs these those whom whose ' +
    'whatever some any every each all both such but nor yet because whether whenever while as then than am were be ' +
    'been being has had having did doing done would shall should could may might must ought gonna wanna gotta needs ' +
    'gets getting go goes going went re ve ll d m im ive id youre theyre weve dont cant wont didnt doesnt isnt ' +
    'arent wasnt werent hasnt havent hadnt couldnt shouldnt wouldnt aint thats whats wheres hows theres heres shes ' +
    'hes never always often sometimes already still just only even also too very really quite now here there today ' +
    'tonight yesterday soon later again ever almost maybe perhaps please pls plz thanks thank ok okay yes yeah oh ' +
    'omg wtf idk asap rn next r u ur wat wut shud shld supposed expect pretty sure guess probably want wants help ' +
    'hey hi hello um uh god sorry at by about like isn aren wasn weren didn doesn hasn haven hadn couldn shouldn ' +
    'wouldn ain let lets himself themselves').split(' '));
  const NUMBER = /^\d+(st|nd|rd|th|am|pm|cm|s|h|secs?|mins?|minutes?|hrs?|hours?|days?|wks?|weeks?)?$/;
  // Where a search names entries of a list: the positions they cover, and their words.
  function spans(all, list) {
    const at = new Set(), found = [], starts = [];
    for (const p of list) for (let i = 0; i + p.length <= all.length; i++)
      if (p.every((w, j) => all[i + j] === w)) {
        p.forEach((_, j) => at.add(i + j));
        found.push(...p);
        starts.push([i, p]);
      }
    return { at, found, starts };
  }
  // A choice's phrases count only in context: the search names one (or a weak phrase), names none of its "unless"
  // entries, and every other word is everyday (PLAIN, a number or a stop word), part of a "context" entry the search
  // names, a word of the choice's label or hint, or, next to a full phrase only, an "alongside" word. "the baby is
  // coming" counts; "the baby is coming down with a fever" doesn't, and a word nobody foresaw leaves the search ranked
  // as without the fields. Returns the words found for the choice (phrase and context words), and the search's other
  // words ("bleeding", "flood"): guides that find those stay listed.
  function namedWords(all, words, { phrases, weak, who, own, beside, context, unless }, stop) {
    const loose = spans(all, weak), near = spans(all, context), strong = spans(all, phrases);
    // A weak phrase right after one of "who" is a full phrase: "my water broke", "wife s water broke".
    for (const [i, p] of loose.starts) for (const w of who)
      if (i >= w.length && w.every((x, j) => all[i - w.length + j] === x)) {
        for (let j = i - w.length; j < i + p.length; j++) strong.at.add(j);
        strong.found.push(...w, ...p);
      }
    const plain = w => PLAIN.has(w) || NUMBER.test(w) || !!(stop && stop.has(w));
    // Each word must stand where a phrase or context entry was named ("no water" after "my water broke" does not).
    const fits = (w, i) => strong.at.has(i) || loose.at.has(i) || near.at.has(i) || plain(w) || own.has(w) ||
      (strong.at.size > 0 && beside.has(w));
    const none = !(strong.at.size || loose.at.size) || unless.some(p => names(all, p)) || !all.every(fits);
    if (none) return { hit: [], also: [] };
    // With only a weak phrase, the guides its own words find stay listed too ("water broke last night": tap water).
    const hit = [...strong.found, ...loose.found, ...near.found], kept = strong.at.size ? hit : near.found;
    return { hit, also: words.filter(w => !kept.includes(w) && !plain(w)) };
  }
  function rankTopics(q, topics, stop) {
    const words = queryWords(q, stop);
    if (!words.length || !topics) return [];
    const all = splitWords(q);
    const last = all.length && all[all.length - 1] === words[words.length - 1] ? words.length - 1 : -1;
    const sum = ws => ws.reduce((a, b) => a + b, 0);
    const score = byForm => {
      const out = [], also = new Set(), found = new Map(), phrased = new Set();
      // Weights of the search's words in a text: 1 or 0 by word form on the second pass, else as scorer says.
      const wt = (byForm ? f => words.map(w => f(w, stop) ? 1 : 0) : f => weights(f, words, last, stop));
      for (const t of topics) {
        const m = topicMatchers(t);
        const named = byForm ? new Map() : new Map(m.phrases.map(x => {
          const { hit, also: more } = namedWords(all, words, x, stop);
          more.forEach(w => also.add(w));
          if (hit.length) phrased.add(t);
          return [x.c, hit];
        }));
        const inNamed = w => [...named.values()].some(ws => ws.includes(w));
        const hw = wt(byForm ? m.hayForm : m.hay);
        const s = sum(words.map((w, i) => inNamed(w) ? 1 : hw[i]));
        let best = null, bs = 0, bf = [];
        for (const { c, has, hasForm } of m.choices) {
          const ws = named.get(c) || [], cw = wt(byForm ? hasForm : has).map((x, i) => ws.includes(words[i]) ? 1 : x);
          const fs = sum(cw), f = words.filter((_, i) => cw[i] > 0);
          if (fs > bs || (ws.length && fs === bs)) { bs = fs; best = c; bf = f }
        }
        found.set(t, bf);
        const u = m.urgent.find(x => x.phrases.some(p => names(all, p)));
        if (u) best = u.c;
        if (s || bs) out.push({ t, c: best, s: s + bs * 1.5, u: !!u });
      }
      return { out, also, found, phrased };
    };
    let { out, also, found, phrased } = score(false);
    if (!out.length) ({ out, also, found, phrased } = score(true));
    out.sort((a, b) => phrased.has(b.t) - phrased.has(a.t) || b.s - a.s);
    const kept = o => phrased.has(out[0]?.t) && o !== out[0] && !o.u && found.get(o.t).some(w => also.has(w));
    const shown = [out[0], ...out.filter(kept), ...out.filter(o => o !== out[0] && !kept(o) && o.s >= out[0].s * 0.6)]
      .filter(Boolean);
    // A guide whose urgent phrase the search names comes first, even below the cut ("unconscious in the flood water").
    // Without one, the list is exactly as before.
    const urgent = out.filter(o => o.u);
    return [...urgent, ...shown.filter(o => !o.u)].slice(0, 3).map(({ t, c, s }) => ({ t, c, s }));
  }

  root.SearchWords = Object.freeze({ fold, splitWords, queryWords, matcher, rankTopics, hasSegmenter: () => !!segmenter() });
})(globalThis);
