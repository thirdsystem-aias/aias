# Sharing levels for client work, version 1.0

*Finished draft for Pablo's review · Sun 29 Nov 2026 · branch `sp-drafts-v1` · nothing published or sent*

Built from `claude/sharing-levels-policy-v1-draft.md` (Mon 23 Nov), which follows the S&P lessons work order v1.2, section 2. Pablo approved all items on Mon 23 Nov, 7:58 am, with the recommended answers, among them (c) keep the public level off, (i) the standing rules, with rule 3 (every client report carries its sharing level on its cover and in the report register), and (j) the client quoting rules (companion page `02b-client-quoting-rules-v1.0.md`).

**Gate.** None on the internal policy. Light gate on the report template change (the cover label). The client terms clause goes to the business lawyer. The runner sends nothing and contacts no one; Pablo sends any private copy.

**Where it gets written.** The internal roadmap doc and the business plan's next draft (Stage 0 runs to Dec 31); the client terms, for the lawyer's review; the marketing literature only at its next revision (Version 1.0 is frozen).

**Marks.** `[OPEN n]` is a question still with Pablo, with its default in the review packet.

---

## Part A. The policy

### Sharing levels for Diagnostic and Tracking reports

A client's purchase decides who sees a result. The method stays the same for everyone: same pipeline, same template, same scoring. Only the cover label and the list of people who receive the report change.

| Level | Who receives the report | Cover | Register | Status |
|---|---|---|---|---|
| **Confidential** (default) | The client only | "Confidential" and the report code `[OPEN 1]` | `distribution: confidential` | Offered |
| **Private** | The client plus parties the client names, for example its agency, board or investors | "Private" and the report code | `distribution: private`, with the recipient list | Offered |
| **Public** | Anyone | n/a | n/a | Off |

**Confidential is the default.** Every Diagnostic and Tracking report starts confidential, and nothing about it goes beyond the client.

**Private is on the client's written request.** The client names the parties, and the list goes in the report register. Adding someone later is also a written request, and the register is updated the same day `[OPEN 2]`.

**Public is off.** Publishing a client's study would bend the independence rule for public studies, which have no focal brand, no lessons addressed to a brand and no brand contacted. It stays off at least through the first three pilots, and any later change is Pablo's go (item (c), approved).

**Moving between levels.** A client can move a report from confidential to private in writing. Moving it back stops new sharing only, so copies already sent aren't recalled `[OPEN 3]`.

**What a level never changes.** Payment and sharing level never change a score, a method, or whether a public result is published.

**Who sends.** Pablo sends any private copy. The runner prepares the files and the register entry and contacts no one.

**On the cover (standing rule 3, approved).** Every client report carries its sharing level, confidential or private, on its cover and in the report register. In a Diagnostic, the short independence statement on the inside cover or last page adds one line, "Sharing level: Confidential" (or "Private"), matching the cover `[OPEN 4]`.

**Quoting.** A client may quote its own score under the client quoting rules. Quoting a score leaves the report at its level, confidential or private `[OPEN 5]`.

**Later, on Pablo's go.** A public check page where anyone holding a Third System report can confirm its code and SHA-256 against the register, without the register showing what's inside.

---

## Part B. How each level applies to reports

Public studies, the Index and client work run on the same method and are different products. Public studies and the Index are self-funded, free to read and follow the independence rule. Client work is paid for by the brand it measures and is never published.

| Report | Sharing level | Notes |
|---|---|---|
| Flagship (FL) | Public | Self-funded, free to read |
| Synthesis report (SY) | Public | Same |
| Category study (CS) | Public | Same, under the independence rule |
| Brief or snapshot (BR) | Public | Same |
| Diagnostic (DG) | Confidential by default; private on the client's written request | Never public while item (c) stands. Code `TS-DG-{client code}-rN` |
| Tracking | Confidential by default; private on the client's written request | Same rules as DG. The report code list has no Tracking type yet `[OPEN 6]` |
| Held studies v0.38 and v0.39 | Public (on OSF), held from the website | See below |

### The held studies, v0.38 and v0.39

- **What they are.** Independent category studies. No brand commissioned, funded or reviewed them, and they're never used as a client success story (messaging standard, release decision of Nov 9). No client controls their level.
- **The website.** Both stay off the public website. The build removes them and fails if any trace reaches the export, and a unit test and the held-study check guard that. Only Pablo's go releases either one.
- **OSF.** Both stay public on OSF project ec6wh, and their data statements cite DOI 10.17605/OSF.IO/EC6WH (Pablo, Thu Nov 26, 12:18 am, recorded in CLAUDE.md). This settles the draft's question about v0.38: it is recorded `public`, like v0.39.
- **The v0.38 copy in Drive.** Where the internal outreach list calls it an "example private report", it's a sample of what a private report looks like, and no client's report. Any outward use stays under the messaging standard and needs Pablo's go while v0.38 is held.

---

## Part C. The `distribution` field in `report_catalogue`

`brand/report_specs.json` holds the report register under `report_catalogue`. The work order adds one field. It's a locked brand file, so the change goes to Pablo as a diff before it joins a published branch, and it bumps the file's version.

**Already built, on a local branch.** Commit 8eb1c35 on `sp2-distribution` (Tue Nov 24, 6:04 pm) adds the field and its checks: every one of the 64 register entries gets `distribution: public`, held v0.38 and v0.39 stay `public` with their existing `held: true`, and `report_code.validate_catalogue()` checks the rules below (register tests 31 of 31). It is local only, for Pablo to see the diff.

**Field.** `distribution`, with values `confidential`, `private` or `public`.

**Default.** `confidential`. An entry without the field reads as confidential, so a report is never treated as shareable by mistake, and every published report sets `public` explicitly.

**Checks.**
- A DG or Tracking entry is `confidential` or `private` while item (c) stands. `public` on a client report is a blocker.
- A `private` entry carries `recipients`: the named parties, as the client listed them, with the date of the client's written request.
- A level change appends a row to `distribution_history` (date, from, to, reference to the client's request). Earlier rows are never removed.
- The website hold uses the register's existing `held` field `[OPEN 7]`.

| Type | Code pattern | `distribution` | Other fields |
|---|---|---|---|
| FL, SY, CS, BR | `TS-{type}-{study}-rN` | `public` | none |
| DG | `TS-DG-{client code}-rN` | `confidential` (default) or `private` | `recipients` when private; `distribution_history` |
| v0.38 and v0.39 (CS) | `TS-CS-v0.38-rN`, `TS-CS-v0.39-rN` | `public` | `held: true` |

---

## Part D. Client terms clause (for the business lawyer)

> **Sharing level.** Each report is confidential unless the client asks in writing for it to be private. A confidential report is for the client only. A private report is for the client and the parties the client names in writing. Third System does not publish client reports. The client may move a report from confidential to private in writing. Moving it back stops new sharing only. The sharing level never changes a score or the method. The client may quote its scores only under the quoting rules in these terms.

---

## Open questions (defaults in the review packet)

1. The cover word "Confidential" with the report code.
2. A recipient added later: written request, register updated the same day.
3. Moving back to confidential: copies already sent aren't recalled.
4. The "Sharing level" line under the short independence statement in a Diagnostic.
5. Quoting a score leaves the report's level unchanged.
6. A report code type for Tracking.
7. The website hold: the register's existing `held` field, in place of the draft's new `website_hold`.

## Revision notes

- Draft · 23 Nov 2026 · `claude/sharing-levels-policy-v1-draft.md`.
- v1.0 candidate · 29 Nov 2026 · plain wording; v0.38 recorded `public` from Pablo's Nov 26 decision; Part C points to the field already built on `sp2-distribution` (8eb1c35) and uses its `held` field; no decision or number changed.
