// Driver for the offline mock test (items JSON made from packets_all.csv by mock_run.sh).
// r2 (2026-11-11): also prints the questions and options of R01's first item (QCHECK), the sign-up
// form's description (SIGNUP), and the parsed labels of one response per tone option (TONECHECK).
// r3 (2026-11-21, pre-registration r2): Part 2 (P2CHECK: brands met, A/B/C wording, page navigation),
// the identity tab (IDCHECK), and the sign-up record (SIGNUP equals the live form's description).
// r4 (2026-12-02, pre-registration r2 as locked): packets from CONFIG.PROLIFIC_FIRST on are Prolific forms
// (PROCHECK: Prolific ID page, completion code, Prolific guide and consent text, no April 21 / classmates line).
var rows = JSON.parse(read(ITEMS_JSON));
SHEETS.items = new Sheet('items'); SHEETS.items.v = rows;
rows.slice(1).forEach(function (r) { if (isProlific_(r[0])) CONFIG.PROLIFIC_CODES[r[0]] = 'MOCK' + r[0]; });
buildLabelForms();
var tr = SHEETS.tracker.v, nForms = tr.length - 1;
print('forms built', nForms, 'status', JSON.stringify(tr.slice(1).map(function (r) { return r[2]; })
  .filter(function (s, i, a) { return a.indexOf(s) === i; })));
var f1 = FORMS[tr[1][3]], kinds = {}, maxHelp = 0, req = 0;
f1.items.forEach(function (it) { kinds[it.kind] = (kinds[it.kind] || 0) + 1; if (it.req) req++;
  if (it.setHelpText && it.setHelpText.length > maxHelp) maxHelp = it.setHelpText.length; });
print('form R01 items by kind', JSON.stringify(kinds), 'required', req, 'max helpText', maxHelp);
var by = readItems_(), nBrands = 0, nLab = 0;
Object.keys(by).forEach(function (s) { nBrands += brandsMet_(by[s]).length; nLab += by[s].length; });
var nPro = Object.keys(by).filter(isProlific_).length;
print('map rows', SHEETS.map.v.length - 1, 'expected', 5 * nLab + nForms + 3 * nBrands + nPro);
var rp = tr.filter(function (r) { return r[0] === CONFIG.PROLIFIC_FIRST; })[0], fp = FORMS[rp[3]];
var f1q = f1.items.filter(function (it) { return it.kind === 'addMultipleChoiceItem'; })
  .map(function (it) { return [it.setTitle, it.setChoiceValues, it.setHelpText || ''].join('|'); });
var fpq = fp.items.filter(function (it) { return it.kind === 'addMultipleChoiceItem'; })
  .map(function (it) { return [it.setTitle, it.setChoiceValues, it.setHelpText || ''].join('|'); });
print('PROCHECK ' + JSON.stringify({ n_prolific: nPro, n_student: nForms - nPro, first: CONFIG.PROLIFIC_FIRST,
  rater_types: tr.slice(1).map(function (r) { return r[0] + ':' + r[11]; }).join(','),
  title: fp.title, first_item: [fp.items[0].kind, fp.items[0].setTitle, fp.items[0].req],
  confirmation: fp.setConfirmationMessage, student_confirmation: f1.setConfirmationMessage,
  desc_has_prolific_statement: fp.setDescription.indexOf(PROLIFIC_STATEMENT) >= 0,
  desc_has_student_statement: fp.setDescription.indexOf(STATEMENT) >= 0,
  desc_has_prolific_guide: fp.setDescription.indexOf(CONFIG.PROLIFIC_GUIDE_URL) >= 0,
  no_april_classmates_video_sva: !/April 21|classmates|video|SVA/.test(fp.setDescription + fp.title + fp.setConfirmationMessage),
  student_has_april_line: f1.setDescription.indexOf('classmates before April 21') >= 0,
  part1_questions_same_as_student: JSON.stringify(f1q.slice(0, 4).map(function (s) { return s.split('|').slice(0, 2); }))
    === JSON.stringify(fpq.slice(0, 4).map(function (s) { return s.split('|').slice(0, 2); })),
  part2_titles_same: JSON.stringify(fp.items.filter(function (it) { return /^[ABC]\. /.test(it.setTitle || ''); })
    .slice(0, 3).map(function (it) { return it.setTitle; })) === JSON.stringify(P2_TITLES) }));
var q = f1.items.filter(function (it) { return it.kind === 'addMultipleChoiceItem'; }).slice(0, 4)
  .map(function (it) { return { title: it.setTitle, choices: it.setChoiceValues, help: it.setHelpText || '' }; });
print('QCHECK ' + JSON.stringify(q));
print('DESC_HAS_STATEMENT ' + (f1.setDescription.indexOf(STATEMENT) >= 0));
// Part 2 of R01: one A page per brand met; A's "No" jumps to the next brand's page (SUBMIT after the last).
var b1 = brandsMet_(by[tr[1][0]]), its = f1.items, pages = [], knows = [], skipIt = null, navOk = true;
its.forEach(function (it, k) {
  if (it.kind === 'addPageBreakItem' && /^Part 2 · brand /.test(it.setTitle)) pages.push(it);
  if (it.kind === 'addMultipleChoiceItem' && it.setTitle === P2_TITLES[0]) knows.push({ it: it, k: k });
  if (it.setTitle === P2_SKIP_TITLE) skipIt = it;
});
knows.forEach(function (x, i) {
  var c = x.it.choices, want = i + 1 < pages.length ? pages[i + 1] : 'SUBMIT';
  if (!c || c.length !== 3 || c[0].nav !== 'CONTINUE' || c[1].nav !== 'CONTINUE' || c[2].nav !== want) navOk = false;
  if (its[x.k - 1] !== pages[i]) navOk = false;                       // A sits right after its brand page
  if (its[x.k + 1].kind !== 'addPageBreakItem' || its[x.k + 2].setTitle !== P2_TITLES[1]
      || its[x.k + 3].setTitle !== P2_TITLES[2]) navOk = false;       // then B and C on their own page
});
var self1 = its.filter(function (it) { return it.setTitle === P2_TITLES[1]; })[0];
print('P2CHECK ' + JSON.stringify({ brands: b1.length, pages: pages.length, know_items: knows.length, nav_ok: navOk,
  skip: skipIt && skipIt.choices.map(function (c) { return [c.value, c.nav]; }),
  titles: P2_TITLES, know: knows[0].it.setChoiceValues, scale: self1.setChoiceValues,
  p2_required: knows.some(function (x) { return x.it.req; }) || self1.req,
  first_page: pages[0].setTitle,
  order_ok: its.indexOf(skipIt) < its.indexOf(pages[0]) && its.filter(function (it, k) {
    return k > its.indexOf(skipIt) && it.setTitle && /^\d\. /.test(it.setTitle); }).length === 0 }));
buildSignupForm();
var su = null; for (var k in FORMS) if (FORMS[k].title === SIGNUP.form_title) su = FORMS[k];
print('SIGNUP ' + JSON.stringify({ title: su.title, equals_live_description: su.setDescription === SIGNUP.description,
  questions: su.items.map(function (it) { return it.setTitle; }), confirmation: su.setConfirmationMessage }));
// Simulate: R01 answers everything (twice: the second must be ignored); R02 never submits.
function respond(form, ts, pick) {
  var irs = form.items.filter(function (it) { return it.kind === 'addMultipleChoiceItem' || it.kind === 'addTextItem'; })
    .map(function (it, k) { var ch = Array.isArray(it.setChoiceValues) ? it.setChoiceValues : null; var val = ch ? ch[pick(k, ch.length)] : 'note ' + k;
      return { getItem: function () { return it; }, getResponse: function () { return val; } }; });
  form.responses.push({ getTimestamp: function () { return ts; }, getItemResponses: function () { return irs; } });
}
// k counts answer fields (5 per item); item i's tone answer is field 5i, so item i gets TONE[i % 6].
// Then Part 2: field 5n is the skip question (answer Part 2); brand j has fields A, B, C: A = j % 3, B and C cycle.
var n1 = tr[1][1];
respond(f1, new Date(2026, 10, 30), function (k, n) {
  if (k < 5 * n1) return n === 6 ? (k / 5) % 6 : k % n;
  if (k === 5 * n1) return 0;
  var r = k - 5 * n1 - 1, j = Math.floor(r / 3);
  return r % 3 === 0 ? j % 3 : (r + j) % n; });
respond(f1, new Date(2026, 11, 1), function () { return 0; });
collectLabels();
var lab = SHEETS.labels.v, idt = SHEETS.identity.v;
print('label rows', lab.length - 1, 'expected', tr[1][1]);
print('TONECHECK ' + JSON.stringify(lab.slice(1).filter(function (r) { return r[1] <= 6; })
  .map(function (r) { return [r[3], r[4], r[5]]; })));
print('identity rows', idt.length - 1, 'expected', b1.length);
print('IDCHECK ' + JSON.stringify({ head: idt[0], first: idt.slice(1, 4).map(function (r) { return r.slice(1, 8); }),
  brands_in_order: idt.slice(1).map(function (r) { return r[2]; }).join('|') === b1.map(function (x) { return x.brand; }).join('|') }));
print(JSON.stringify(lab[0])); print(JSON.stringify(lab[1]));
print('tracker R01', JSON.stringify(tr[1].slice(8)), 'R02', JSON.stringify(tr[2].slice(8)));
// r4: a Prolific packet answers (first option everywhere); its Prolific ID goes to the private prolific_ids tab only.
respond(fp, new Date(2026, 11, 4), function () { return 0; });
collectLabels();
var pid = SHEETS.prolific_ids.v, lab2 = SHEETS.labels.v;
print('PIDCHECK ' + JSON.stringify({ head: pid[0], rows: pid.slice(1).map(function (r) { return r.slice(0, 2); }),
  labels_for_prolific: lab2.slice(1).filter(function (r) { return r[0] === rp[0]; }).length, expected: rp[1],
  id_not_in_labels: JSON.stringify(lab2).indexOf('"note 0"') < 0, tracker: tr.filter(function (r) { return r[0] === rp[0]; })[0].slice(8) }));
