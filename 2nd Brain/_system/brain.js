#!/usr/bin/env node
// brain.js — deterministic retrieval over the estate's second-brain indexes.
// Principle: code before the model. Score index lines WITHOUT opening files,
// open only the single best file, return only the answering section.
//
//   node brain.js find "<question>" [--root <dir>]... [--json]
//   node brain.js check [--root <dir>]...
//   node brain.js bench
//
// Default index sources (override by passing --root one or more times):
//   1. Every OKF index.md under the vault root (BRAIN_VAULT_DIR, else auto-detected)
//   2. ~/.claude/projects/<HOME-with-slashes-as-dashes>/memory/MEMORY.md
//   3. ~/.claude/skills/index.md (skill router table)

const fs = require('fs');
const path = require('path');

const HOME = process.env.HOME;

// Vault root. The estate runs on two machines with two layouts (~/2nd-brain here,
// ~/2nd Brain elsewhere), so resolve at runtime instead of hardcoding either.
// Ordered by preference; BRAIN_VAULT_DIR overrides. Falls back to the original path.
const VAULT_CANDIDATES = [
  path.join(HOME, '2nd-brain'),
  path.join(HOME, '2nd Brain', '2nd Brain'),
];
const VAULT = process.env.BRAIN_VAULT_DIR
  || VAULT_CANDIDATES.find(p => fs.existsSync(p))
  || VAULT_CANDIDATES[VAULT_CANDIDATES.length - 1];

// Claude Code names a project dir by replacing '/' with '-' in its path. Deriving that
// from HOME yields '-Users-phill-mac' where HOME=/Users/phill-mac — byte-identical to the
// hardcoded value this replaces, so it is a no-op there and correct on every other machine.
const MEMORY_DIR = path.join(HOME, '.claude', 'projects', HOME.replace(/\//g, '-'), 'memory');
const MEMORY_MD = path.join(MEMORY_DIR, 'MEMORY.md');
const SKILLS_DIR = path.join(HOME, '.claude', 'skills');
const SKILLS_INDEX = path.join(SKILLS_DIR, 'index.md');

const STOP = new Set(('a an the and or but if then than so of in on at to for from by with without ' +
  'is are was were be been being do does did done have has had having what which who whom whose ' +
  'when where why how our your my their its his her we you i they it this that these those there ' +
  'here can could should would will shall may might must not no yes any all some most more less ' +
  'about into over under between use used using get got make made need want know tell show find ' +
  'me us please just also very really actually currently latest new old own').split(/\s+/));

function keywords(q) {
  return [...new Set(q.toLowerCase().replace(/[^a-z0-9\s-]/g, ' ').split(/[\s-]+/)
    .filter(w => w.length > 1 && !STOP.has(w)))];
}

function safeRead(p) { try { return fs.readFileSync(p, 'utf8'); } catch { return null; } }

// ---------- index parsing: entries = {name, desc, file, source} ----------

function okfIndexes(root) {
  const out = [];
  (function walk(dir, depth) {
    // Deepest index.md measured from the vault root is exactly 6, so the old cap of 6 had
    // zero headroom: one more nesting level and an index vanishes from recall silently.
    if (depth > 10) return;
    let items; try { items = fs.readdirSync(dir, { withFileTypes: true }); } catch { return; }
    for (const it of items) {
      if (it.name.startsWith('.') || it.name === 'node_modules') continue;
      const p = path.join(dir, it.name);
      if (it.isDirectory()) walk(p, depth + 1);
      else if (it.name === 'index.md') out.push(p);
    }
  })(root, 0);
  return out;
}

function parseOkf(indexPath) {
  const txt = safeRead(indexPath); if (!txt) return [];
  const dir = path.dirname(indexPath);
  const entries = [];
  for (const line of txt.split('\n')) {
    const m = line.match(/^- \[\[([^\]|]+?)(?:\|[^\]]*)?\]\](?:\s*—\s*(.*))?$/);
    if (!m || m[1].endsWith('/index')) continue;
    const file = path.join(dir, m[1] + '.md');
    if (fs.existsSync(file)) entries.push({ name: m[1], desc: m[2] || '', file, source: 'vault' });
  }
  return entries;
}

function parseMemory() {
  const txt = safeRead(MEMORY_MD); if (!txt) return [];
  const entries = [];
  for (const line of txt.split('\n')) {
    if (!line.startsWith('- ')) continue;
    const desc = (line.match(/\s—\s(.*)$/) || [])[1] || '';
    // MEMORY.md intentionally packs related cards onto one bullet. Parse every
    // Markdown link, not only the first, or valid cards falsely report as drift.
    for (const m of line.matchAll(/\[([^\]]+)\]\(([^)]+\.md)\)/g)) {
      const file = path.join(MEMORY_DIR, m[2]);
      if (fs.existsSync(file)) entries.push({ name: m[1], desc, file, source: 'memory' });
    }
  }
  return entries;
}

function parseSkills() {
  const txt = safeRead(SKILLS_INDEX); if (!txt) return [];
  const entries = [];
  for (const line of txt.split('\n')) {
    const m = line.match(/^\|([^|]+)\|\s*`([^`]+)`\s*\|$/);
    if (!m) continue;
    const file = path.join(SKILLS_DIR, m[2].trim(), 'SKILL.md');
    if (fs.existsSync(file)) entries.push({ name: m[2].trim(), desc: m[1].trim(), file, source: 'skill' });
  }
  return entries;
}

function collectEntries(roots) {
  const entries = [];
  const vaultRoots = roots.length ? roots : [VAULT];
  for (const r of vaultRoots) for (const idx of okfIndexes(r)) entries.push(...parseOkf(idx));
  if (!roots.length) { entries.push(...parseMemory()); entries.push(...parseSkills()); }
  return entries;
}

// ---------- scoring (no file opened yet) ----------

// Rarity-weighted (IDF) scoring, 22/10/2026. The old rule (+3 per keyword in the file name,
// +1 in the description) let long descriptive filenames beat the right page: the vault's own
// NN-short-slug convention lost every time to a slug that repeated common words like
// "agents" or "pipeline". Now each keyword is worth log(N/df) over all index entries, counted
// once whether it hits the name or the description, plus a half-weight bonus for a name hit.
// Measured on a 20-question set + 9 held-out questions: 12/20 -> 19/20 and 6/9 -> 9/9; the
// brain-bench.json cases scored the same before and after.
let IDF = {};
function computeIdf(entries, kws) {
  const N = entries.length; IDF = {};
  for (const k of kws) {
    let df = 0;
    for (const e of entries) if ((e.name + ' ' + e.desc).toLowerCase().includes(k)) df++;
    IDF[k] = Math.log((N + 1) / (df + 1));
  }
}

function scoreEntry(e, kws) {
  const name = e.name.toLowerCase(), desc = e.desc.toLowerCase();
  let s = 0;
  for (const k of kws) {
    const w = IDF[k] ?? 1, n = name.includes(k);
    if (n || desc.includes(k)) s += w;
    if (n) s += 0.5 * w;
  }
  return s;
}

// ---------- section extraction (one file opened) ----------

function bestSection(file, kws) {
  const txt = safeRead(file); if (txt === null) return null;
  const lines = txt.split('\n');
  const sections = []; let cur = { heading: '(top)', lines: [], start: 1 };
  lines.forEach((l, i) => {
    if (/^#{1,4}\s/.test(l)) { sections.push(cur); cur = { heading: l.replace(/^#+\s*/, ''), lines: [], start: i + 1 }; }
    else cur.lines.push(l);
  });
  sections.push(cur);
  let best = sections[0], bestScore = -1;
  for (const sec of sections) {
    const h = sec.heading.toLowerCase(), body = sec.lines.join(' ').toLowerCase();
    let s = 0;
    for (const k of kws) {
      if (h.includes(k)) s += 3;
      s += Math.min(3, (body.split(k).length - 1));
    }
    if (s > bestScore) { bestScore = s; best = sec; }
  }
  return { ...best, bytes: Buffer.byteLength(txt), score: bestScore };
}

// If the winning section is essentially a pointer, follow it once.
function followPointer(sec, fromFile) {
  const content = sec.lines.filter(l => l.trim()).join('\n');
  if (content.length > 400) return null;
  const wiki = content.match(/\[\[([^\]|]+?)(?:\|[^\]]*)?\]\]/);
  const md = content.match(/\]\(([^)]+\.md)\)/);
  let target = null;
  if (wiki) target = path.join(path.dirname(fromFile), wiki[1] + '.md');
  else if (md && !md[1].startsWith('http')) target = path.resolve(path.dirname(fromFile), md[1]);
  return target && fs.existsSync(target) ? target : null;
}

// ---------- commands ----------

function parseArgs(argv) {
  const roots = [], rest = []; let json = false;
  for (let i = 0; i < argv.length; i++) {
    if (argv[i] === '--root') roots.push(path.resolve(argv[++i]));
    else if (argv[i] === '--json') json = true;
    else rest.push(argv[i]);
  }
  return { roots, rest, json };
}

function find(question, roots, json, throwOnMiss) {
  const t0 = Date.now();
  const kws = keywords(question);
  const entries = collectEntries(roots);
  computeIdf(entries, kws);
  const ranked = entries.map(e => ({ e, s: scoreEntry(e, kws) }))
    .filter(x => x.s > 0).sort((a, b) => b.s - a.s);
  if (!ranked.length) {
    if (throwOnMiss) throw new Error('no match');
    console.log(`NO MATCH in ${entries.length} index entries for keywords: ${kws.join(', ')}`);
    console.log('Fall back to Grep — then add the missing index line so next time is deterministic.');
    process.exit(2);
  }
  const top = ranked[0].e;
  let sec = bestSection(top.file, kws);
  let opened = [top.file];
  const ptr = sec && followPointer(sec, top.file);
  if (ptr) { const s2 = bestSection(ptr, kws); if (s2 && s2.score >= sec.score) { sec = s2; opened.push(ptr); } }
  const ms = Date.now() - t0;
  const result = {
    question, keywords: kws, ms,
    entries_scored: entries.length, files_opened: opened.length,
    bytes_read: opened.reduce((n, f) => n + fs.statSync(f).size, 0),
    file: opened[opened.length - 1], section: sec.heading,
    evidence: sec.lines.slice(0, 60).join('\n').trim(),
    runners_up: ranked.slice(1, 5).map(x => `${x.e.file} (${x.s})`),
  };
  if (json) { console.log(JSON.stringify(result, null, 2)); return result; }
  console.log(`# ${result.file} → "${result.section}"`);
  console.log(`# scored ${result.entries_scored} index entries, opened ${result.files_opened} file(s), ${result.bytes_read} bytes, ${ms}ms`);
  if (result.runners_up.length) console.log(`# runners-up: ${result.runners_up.join(' | ')}`);
  console.log('');
  console.log(result.evidence);
  return result;
}

function check(roots) {
  let drift = 0;
  const vaultRoots = roots.length ? roots : [VAULT];
  for (const r of vaultRoots) for (const idx of okfIndexes(r)) {
    const dir = path.dirname(idx);
    const listed = new Set(parseOkf(idx).map(e => path.basename(e.file)));
    const txt = safeRead(idx) || '';
    for (const line of txt.split('\n')) {
      const m = line.match(/^- \[\[([^\]|/]+?)(?:\|[^\]]*)?\]\]/);
      if (m && !fs.existsSync(path.join(dir, m[1] + '.md'))) { console.log(`MISSING FILE  ${dir}: [[${m[1]}]] listed but no ${m[1]}.md`); drift++; }
    }
    for (const f of fs.readdirSync(dir).filter(f => f.endsWith('.md') && f !== 'index.md')) {
      if (!listed.has(f)) { console.log(`UNINDEXED     ${path.join(dir, f)}`); drift++; }
    }
  }
  if (!roots.length) {
    const listed = new Set(parseMemory().map(e => path.basename(e.file)));
    for (const f of fs.readdirSync(MEMORY_DIR).filter(f => f.endsWith('.md') && f !== 'MEMORY.md' && f !== 'README.md')) {
      if (!listed.has(f)) { console.log(`UNINDEXED     memory/${f} (no MEMORY.md line)`); drift++; }
    }
  }
  console.log(drift ? `\n${drift} drift issue(s). An index that lies is worse than no index — fix now.` : 'Index clean: every line has a file, every file has a line.');
  process.exit(drift ? 1 : 0);
}

// 2-place rule lint for the skills catalogue: dirs ↔ README.md, router → dirs.
function checkSkills() {
  let drift = 0;
  const readme = safeRead(path.join(SKILLS_DIR, 'README.md')) || '';
  // Redirect docs under "## Deprecated aliases" are allowed to name quarantined skills.
  const router = (safeRead(SKILLS_INDEX) || '').replace(/## Deprecated aliases[\s\S]*?(?=\n## |$)/, '');
  const BUCKETS = ['library', 'deprecated', 'in-progress', 'personal'];
  const dirs = fs.readdirSync(SKILLS_DIR)
    .filter(n => !n.startsWith('.') && !BUCKETS.includes(n))
    .filter(n => { try { return fs.statSync(path.join(SKILLS_DIR, n)).isDirectory(); } catch { return false; } });
  const withSkill = dirs.filter(d => fs.existsSync(path.join(SKILLS_DIR, d, 'SKILL.md')));
  for (const d of dirs.filter(d => !withSkill.includes(d)))
    { console.log(`NO SKILL.md    ${d}/ (directory without a skill body)`); drift++; }
  // Quarantine rule (skills/CLAUDE.md): bucketed skills must NOT appear in the catalogs.
  for (const b of BUCKETS.slice(1)) {
    let qs; try { qs = fs.readdirSync(path.join(SKILLS_DIR, b)); } catch { continue; }
    for (const q of qs) {
      if (readme.includes(`(${q}/SKILL.md)`)) { console.log(`QUARANTINE     ${b}/${q} still listed in README.md`); drift++; }
      if (new RegExp('`' + q + '`').test(router) && !fs.existsSync(path.join(SKILLS_DIR, q, 'SKILL.md')))
        { console.log(`QUARANTINE     ${b}/${q} still routed in index.md`); drift++; }
    }
  }
  for (const d of withSkill)
    if (!readme.includes(`(${d}/SKILL.md)`)) { console.log(`NOT IN README  ${d}`); drift++; }
  for (const m of readme.matchAll(/\(([^)\s]+)\/SKILL\.md\)/g))
    if (!fs.existsSync(path.join(SKILLS_DIR, m[1], 'SKILL.md')))
      { console.log(`DEAD README    ${m[1]} listed but no ${m[1]}/SKILL.md`); drift++; }
  for (const row of router.matchAll(/\|[^|\n]*\|\s*`([a-z0-9-]+)`\s*\|/g))
    if (!fs.existsSync(path.join(SKILLS_DIR, row[1], 'SKILL.md')))
      { console.log(`DEAD ROUTER    \`${row[1]}\` routed but no ${row[1]}/SKILL.md`); drift++; }
  console.log(drift ? `\n${drift} catalogue drift issue(s).` : `Skills catalogue clean: ${withSkill.length} skills, README + router resolve.`);
  process.exit(drift ? 1 : 0);
}

function bench(roots) {
  const benchFile = roots.length ? path.join(roots[0], 'brain-bench.json') : path.join(__dirname, 'brain-bench.json');
  const cases = JSON.parse(fs.readFileSync(benchFile, 'utf8'));
  let pass = 0;
  for (const c of cases) {
    let r, ok = false;
    const realLog = console.log; console.log = () => {};
    try { r = find(c.question, roots, true, true); ok = r.file.toLowerCase().includes(c.expect_file_contains.toLowerCase()); } catch { }
    console.log = realLog;
    console.log(`\n${ok ? 'PASS' : 'FAIL'}  "${c.question}" → ${r ? r.file : 'no match'} (${r ? r.ms : '-'}ms, ${r ? r.bytes_read : '-'} bytes)`);
    if (ok) pass++;
  }
  console.log(`\n${pass}/${cases.length} passed`);
  process.exit(pass === cases.length ? 0 : 1);
}

const { roots, rest, json } = parseArgs(process.argv.slice(2));
const cmd = rest[0];
if (cmd === 'find' && rest[1]) find(rest.slice(1).join(' '), roots, json);
else if (cmd === 'check') check(roots);
else if (cmd === 'skills') checkSkills();
else if (cmd === 'bench') bench(roots);
else { console.log('usage: brain.js find "<question>" [--root <dir>] [--json] | check | skills | bench'); process.exit(1); }
