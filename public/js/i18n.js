// Translates the page as it is written. The game keeps working in English inside; every text node
// that appears is looked up in the word list, so nothing else has to know about languages.
import words from './words.js';

export const LANGS = { en: 'English', uz: 'O‘zbekcha', ru: 'Русский' };
const rows = words.trim().split('\n').map(l => l.split('|')).filter(r => r.length === 3), ESC = /[.*+?^${}()|[\]\\]/g;
let lang = 'en', exact = new Map(), low = new Map(), shapes = [], cache = new Map(); const kept = new WeakMap(), ATTR = ['placeholder', 'aria-label', 'title', 'alt'], misses = new Set();
export const current = () => lang; export const missing = () => [...misses];
function use(l) {
  lang = LANGS[l] ? l : 'en'; exact = new Map(); low = new Map(); cache = new Map(); shapes = []; misses.clear(); if (lang === 'en') return; const c = lang === 'uz' ? 1 : 2;
  for (const r of rows) { if (!r[0].includes('{}')) { exact.set(r[0], r[c]); low.set(r[0].toLowerCase(), r[c]); continue; } shapes.push([new RegExp('^' + r[0].replace(ESC, '\\$&').replace(/\\\{\\\}/g, '(.+?)') + '$', 's'), r[c].split('{}'), r[0].replace(/\{\}/g, '').length]); } shapes.sort((a, b) => b[2] - a[2]);
}
/** One text. Unknown words stay as they are. */
export function t(s) {
  if (lang === 'en' || !/[A-Za-z]{2}/.test(s)) return s; const m = /^(\s*)([\s\S]*?)(\s*)$/.exec(s), core = m[2].replace(/\s+/g, ' '); if (!core) return s; let r = cache.get(core); if (r === undefined) { r = look(core, 0); if (cache.size > 4000) cache.clear(); cache.set(core, r); } return r === null ? s : m[1] + r + m[3];
}
function look(s, deep) {
  if (exact.has(s)) return exact.get(s); const small = low.get(s.toLowerCase()); if (small !== undefined) return /^[a-z]/.test(s) && !/^[A-Z]{2}/.test(small) ? small[0].toLowerCase() + small.slice(1) : small;
  if (deep < 3) for (const [re, out] of shapes) { const m = re.exec(s); if (!m) continue; const parts = m.slice(1).map(p => (/[A-Za-z]{2}/.test(p) ? part(p, deep + 1) : p)); const r = out.reduce((a, x, i) => a + x + (parts[i] ?? ''), ''); return /^[A-Z]/.test(s) ? r[0].toUpperCase() + r.slice(1) : r; }
  if (!deep) misses.add(s); return null;
}
const part = (p, d) => look(p, d) ?? (/, /.test(p) ? p.split(', ').map(x => look(x, d) ?? x).join(', ') : p);
function text(n) { const k = kept.get(n); if (k && n.data === k.out) return; const src = n.data, out = t(src); kept.set(n, { src, out }); if (out !== src) n.data = out; }
function attrs(e) { let k = kept.get(e); for (const a of ATTR) { const v = e.getAttribute(a); if (v === null || (k && k[a]?.out === v)) continue; k ??= {}; const out = t(v); k[a] = { src: v, out }; if (out !== v) e.setAttribute(a, out); } if (k) kept.set(e, k); }
const skip = n => (n.nodeType === 1 ? n : n.parentElement)?.closest('script,style,[translate=no]');
function walk(root) { if (skip(root)) return; if (root.nodeType === 3) return text(root); if (root.nodeType !== 1) return; attrs(root); const w = document.createTreeWalker(root, 5); for (let n; (n = w.nextNode());) if (n.nodeType === 3) { if (!skip(n)) text(n); } else attrs(n); }
/** Changes the language of everything on the page. */
export function setLang(l) {
  const old = []; const w = document.createTreeWalker(document.body, 5); for (let n; (n = w.nextNode());) { const k = kept.get(n); if (!k) continue; if (n.nodeType === 3) { if (n.data === k.out) old.push(() => { kept.delete(n); n.data = k.src; }); } else for (const a of ATTR) if (k[a] && n.getAttribute(a) === k[a].out) old.push(() => { const s = k[a].src; delete k[a]; n.setAttribute(a, s); }); }
  old.forEach(f => f()); use(l); document.documentElement.lang = lang; walk(document.body);
}
let on = false; export function begin(l) { setLang(l); if (on) return; on = true; new MutationObserver(list => { if (lang === 'en') return; for (const m of list) { if (m.type === 'characterData') { if (!skip(m.target)) text(m.target); } else if (m.type === 'attributes') { if (!skip(m.target)) attrs(m.target); } else for (const n of m.addedNodes) walk(n); } }).observe(document.body, { childList: true, subtree: true, characterData: true, attributes: true, attributeFilter: ATTR }); }
