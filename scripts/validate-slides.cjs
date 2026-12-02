// Structural checks complement, but never replace, official-source review.
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const assert = require('node:assert/strict');
const root = path.resolve(__dirname, '..');
const sources = JSON.parse(fs.readFileSync(path.join(root, 'lectures/authoring/official-sources.json'), 'utf8'));
let slides = 0, verified = 0, drafts = 0;
for (const number of ['01', '02', '03', '04']) {
  const dir = path.join(root, 'lectures', number);
  const html = fs.readFileSync(path.join(dir, 'index.html'), 'utf8');
  const map = JSON.parse(fs.readFileSync(path.join(dir, 'materials/slide-map.json'), 'utf8'));
  const context = {window: {}};
  vm.runInNewContext(fs.readFileSync(path.join(dir, 'lecture-content.js'), 'utf8'), context);
  const messages = context.window.LECTURE_CONTENT;
  const ids = [...html.matchAll(/data-wd-slide="([^"]+)"/g)].map(m => m[1]);
  assert.deepEqual(ids, map.map(x => x.id), number + ': slide map');
  assert.equal(new Set(ids).size, ids.length, number + ': duplicate IDs');
  assert.deepEqual(Object.keys(messages.ko).sort(), Object.keys(messages.en).sort());
  for (const match of html.matchAll(/data-wd-i18n(?:-alt|-aria-label|-title)?="([^"]+)"/g)) {
    for (const locale of ['ko', 'en']) assert.ok(messages[locale][match[1]], match[1]);
  }
  for (const match of html.matchAll(/(?:href|src)="([^"]+)"/g)) {
    const url = match[1];
    if (/^(https?:|data:|#)/.test(url)) continue;
    assert.ok(fs.existsSync(path.resolve(dir, url.split('?')[0])), number + ': missing ' + url);
  }
  for (const slide of map) {
    assert.ok(['curriculum', 'draft', 'verified'].includes(slide.status));
    if (slide.status === 'verified') {
      assert.ok(slide.sources.length && slide.review_note, slide.id);
      assert.deepEqual(slide.sources, slide.source_ids.map(id => sources[id].url), slide.id);
      verified++;
    }
    if (slide.status === 'draft') drafts++;
  }
  assert.ok(!/실전 웹서비스개발|AJOU UNIVERSITY|React Framework/.test(html));
  slides += ids.length;
}
console.log(JSON.stringify({decks: 4, slides, verifiedExamples: verified, draftSlots: drafts, result: 'PASS'}, null, 2));
