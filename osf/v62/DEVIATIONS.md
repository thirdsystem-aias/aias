# AIAS v0.62 — DEVIATIONS log

Non-English wave of the t₄ omnibus panel (r0/r1: French and Japanese; from r2: Spanish, Korean and Chinese; Part E). Entries are numbered; Entry 0 is the pre-acquisition conflict-of-interest screen required for every phase. It documents how conflicts are handled; it is not a blanket "no affiliation" finding.

---

## Entry 0 — Samsung-group conflict-of-interest screen (pre-acquisition; written 2026-11-10, DRAFT r0, PROPOSED, before any study call)

**Context.** The pre-registrant is Director, Corporate Brand Creative and Governance at Samsung Electronics America. v0.62 makes no new brand selection: it re-asks, translated, the questions of the five omnibus registries (v0.19–v0.23, 112 units) exactly as the English t₄ wave (v0.42 r2) does, because its hypotheses compare the French and Japanese values with t₄'s English values on the same units. It is nevertheless a **new paid collection**, and one of its categories, audiophile headphones (v0.19), is a category in which Samsung-group companies sell products: Samsung Electronics (wireless earbuds under its own name) and Harman International, a wholly owned Samsung subsidiary, whose brands include JBL, AKG and Harman Kardon and, since 2025-09-23, the Sound United brands (Denon, Marantz, Bowers & Wilkins, Polk Audio and others). Programme rules applied: categories where Samsung competes are excluded or get this screen before anything else (CLAUDE.md, Industry breadth); Samsung appears only in the paper's Declarations §COI; when a phase carries a registry forward, its COI language conforms to the source phase's locked record; the Denon correction of 2026-11-10 is stated in every COI declaration that carries the v0.19 disclosure.

### Part A — Registry units (string screen)

`python3 osf/v62/scripts/coi_screen_v0_62.py` → `osf/v62/prereg/coi_screen_v0_62_r0.txt`: the 112 registry names checked, whole-word, against 30 Samsung-group names of record (Samsung; Harman and its audio brands; the Sound United brands and Masimo; Cheil, Shilla, Bioepis, Samsung C&T and the fashion brands named in v0.44 DEVIATIONS Entry 0). **One match: Denon (v0.19).** This agrees with v1.11 DEVIATIONS Entry 0's registry string screen (branch v1.11, `osf/methodology/v1_11/anchor/DEVIATIONS.md`: "Only match: Denon (v0.19)"). Method limit: a name check, not an ownership filing per brand.

### Part B — Relationships carried forward unchanged

- **v0.19 headphones.** AKG was substituted with Denon before the v0.19 lock (AKG's parent, Harman International, is a Samsung subsidiary). Correction of 2026-11-10 (verbatim in the pre-registration's COI paragraph): Denon has itself been owned by Harman International since 2025-09-23; the registry therefore includes one Samsung-group brand.
- **v0.22 automotive.** Tier-2/3 component supply relationships of Samsung subsidiaries (Harman International, audio systems; Samsung SDI, battery cells; Samsung Display, infotainment) with several registry brands; non-competitive, no brand-level overlap, no operational restriction on registry composition (v0.22 DEVIATIONS Entry 0, Part B).
- v0.20, v0.21, v0.23: no relationship of record.

### Part C — Handling of the headphones category in this new collection (proposed; the pre-registrant decides)

| Option | What it does | Effect on the study |
|---|---|---|
| **A (proposed)** | Registry unchanged, Denon included, in both languages; disclosed in Declarations §COI; two pre-registered sensitivities beside every test: **S-Denon** (111 units, Denon removed) and **S-Headphones** (96 units; r1 correction of r0's 88, the v0.19 category removed); if a primary verdict differs under either, both are reported in the abstract. Brands named in answers outside the registries (including JBL, AKG, Harman Kardon or Samsung's own) are not coded or reported. | Keeps exact comparability with the English t₄ values (same 112 units), which the primary hypothesis needs; the conflict is visible and its weight on every verdict is shown. Denon was never rated in Ranking on the archived waves (v1.14 calibration, S7), so it carries little weight there. |
| B | As A, but the Denon brand question (Phase A) is not asked in either language (−6 calls) and Denon is dropped from all tests. | No question names a Samsung-group brand; the English comparator must also drop Denon, so the primary set becomes 111 units. Phase B answers still mention Denon when models name it; the category questions do not name brands. |
| C | The headphones category is not collected (−2 × 3 × (6 × 3 + 16) = −204 calls). | Removes the category in which Samsung competes; the primary test runs on 96 units (r1 correction of r0's 88) in four categories; the "full panel" of studies #52/#53 is then incomplete, and the comparison with t₄ loses one of its five categories. |

**Why A.** The study selects no brand and its question is whether the same registry orders alike across languages; removing a unit or a category changes the object being compared and should be the exception, as v1.11 Entry 0 ruled for the same registry ("Denon stays in the registry"). The conflict is mitigated by disclosure, by full automation of acquisition, coding and scoring against locked registries, by the two sensitivities, and by the independence rule (no brand-level lesson, no brand contacted). Option C would be the conservative choice if the pre-registrant prefers that no category where Samsung competes is newly collected.

### Part D — Other checks

- **Translation and markets.** No French or Japanese brand is added; no market is targeted. No Samsung-group company is known to sell in the v0.20, v0.21 or v0.23 categories.
- **Cheil Worldwide** (Samsung affiliate, sells AI-visibility work) is not a registry unit or a probe; whether it serves any registry brand was not screened (client lists are not public); disclosed generally.
- **Independence rule.** No unit is focal; no lesson is addressed to a brand; no brand has been or will be contacted.

**Samsung in the paper.** Samsung appears only in the Declarations §COI of the v0.62 paper (draft text in PRE_REGISTRATION_v0_62_DRAFT_r0.md §10).


### Part E — r2 (2026-11-10/11): languages changed; option A decided

- **Languages.** The pre-registrant decided (2026-11-10, 20:44 CT) that the wave runs in Spanish, Korean and Chinese (Simplified, Mainland usage), replacing French and Japanese. The registries do not change: they are t₄'s 112 units.
- **Headphones option A** is the decision of record (default (3) of 2026-11-10): Denon kept and disclosed, every result also shown without Denon (S-Denon, 111 units) and without the headphones category (S-Headphones, 96 units). `params_v0_62.HEADPHONES_OPTION = "A"`.
- **Korean.** South Korea is Samsung Electronics' home market. Answers in Korean (as in any language) may name Samsung-group brands that are not registry units; such names are never coded or scored (coding counts only the 112 registry units; the r2 alias table adds no alias for any non-registry brand). The pre-registration states this in its Declarations §COI, the only place Samsung is named in the paper.
- **Part D update.** No Spanish, Korean or Chinese brand is added; no market is targeted.


### Part F — r3 (2026-11-11): Samsung-group screen of all 112 units, with Korea in mind (ex ante, before any study call; PROPOSED handling, the pre-registrant decides)

**Scope and method.** The 112 registry units (names as the alias table and the t₄ probe file carry them) were screened on 2026-11-11 (sources read between about 14:55 and 15:15 UTC) for four kinds of Samsung-group tie: (1) **ownership** — the owner as found on the owner's brand page or a dated report (tables below), and the string screen re-run with an extended term list (`coi_screen_v0_62.py` → `osf/v62/prereg/coi_screen_v0_62_r3.txt`: 70 terms; one match, Denon); (2) **distribution or licensing in Korea by a Samsung affiliate** — Samsung C&T's fashion division, its LABEL C and BEAKER shops and 10 Corso Como Seoul (searches in Korean and English; the division's portfolio as reported on 2025-03-17 and 2026-10-12); (3) **Harman brands**, Denon included since 2025-09-23; (4) **Cheil Worldwide and its agencies** — Cheil's client list, the client pages of Iris, McKinney and Barbarian, and searches for agency work for the registry brands and their owners in each category. Two further kinds were met and are recorded for the pre-registrant: Samsung-affiliated retail, and supply relationships beyond v0.22's record. "No tie found" means only that none appeared in the sources checked; it is not a finding that a brand is unaffiliated. Agency accounts change and are not fully public, so check (4) is not exhaustive.

**Carried forward verbatim (source phases' locked handling).**
- v0.19 audiophile headphones, `osf/v19/PRE_REGISTRATION_v0_19.md` §2.3: "**AKG removed from Cell A short-list; Denon substituted.** AKG is Samsung-owned since 2016. The author's COI declaration names Samsung; including AKG would invite the kind of reviewer suspicion AIAS™ 1.0 does not need to absorb. Denon carries comparable heritage stature (founded 1910; AH-D7000 → D9200 audiophile line) and removes the question. Decision rationale recorded here for audit trail." With the correction of record: "Correction (November 10, 2026): Denon, which replaced AKG in the v0.19 registry, has itself been owned by Harman International, a wholly owned subsidiary of Samsung Electronics, since September 23, 2025, when Harman completed its acquisition of Sound United from Masimo; the v0.19 headphones registry therefore includes one Samsung-group brand. The substitution did not achieve its purpose, and this was not noticed until November 10, 2026." (Primary source of record: HARMAN press release, Business Wire, 2025-09-23, https://www.businesswire.com/news/home/20250923135384/en/HARMAN-Completes-Sound-United-Acquisition-to-Expand-Premium-Audio-Leadership, as cited in v1.10 DEVIATIONS Entry 2.) Handling of record: Denon kept (option A), disclosed, S-Denon and S-Headphones (Part E).
- v0.22 automotive, `prereg/v0_22_mega_prompt.md`, DEVIATIONS Entry 0, Part B: "**Screen result:** Three of the 24 brands in the locked v0.22 registry have tier-2/3 supply relationships with Samsung Electronics America (author's primary employer) via Samsung subsidiaries: BMW (Harman audio + Samsung SDI batteries + Samsung Display infotainment), Mercedes-Benz (Harman audio + Samsung Display infotainment), and Volkswagen Group brands including Bentley and Porsche (Samsung SDI battery supply to Stellantis-adjacent platforms). Tesla and Polestar also have tangential Samsung-component exposure at the parts level. These are all tier-2/3 non-competitive supply relationships, not brand-level competition. Samsung Electronics America does not produce or market passenger car brands. The COI relationship does not affect brand recognition or recall measurement by LLM panel and does not impose operational restriction on registry composition. **Disposition:** No deviation from pre-registration warranted. COI disclosed in §COI of the v0.22 SSRN paper per program standard."
- v0.20, v0.21, v0.23: no relationship of record (Part B).

**Result: five new ties, all agency work by Cheil Worldwide or its Iris agency (handled like Denon, below); two supply relationships beyond v0.22's record; one retail channel.**

| Unit | Samsung-group tie found | Source (read 2026-11-11) |
|---|---|---|
| Chevrolet (v0.22) | **Cheil Worldwide** made a Chevrolet Spark spot for GM Korea ("created by Cheil for their client General Motors"; credits: agency Cheil Worldwide, client GM Korea), 2017. Cheil lists General Motors among its major clients. Current status not established. | Branding in Asia, 2017-05-23, https://brandinginasia.com/korea-chevrolet-cheil; https://en.wikipedia.org/wiki/Cheil_Worldwide (owner "Samsung Electronics (28.43%)", parent "Samsung Group"; major clients include General Motors) |
| BMW (v0.22) | **Iris** (Iris Culture) retained as "consumer PR agency for BMW Group, including work across the BMW and MINI brands in the UK", 2018. Later status not established. | Holmes Report, 2018-04-02, https://www.holmesreport.com/latest/article/iris-culture-retains-bmw-group-s-uk-lifestyle-pr-account |
| Bentley (v0.22) | **Iris** renamed "Experiential Agency of Record" of Bentley Motors, Inc. (Americas) "for the next three years", 2021; Bentley is listed among Iris's clients on Iris's agency profile (read 2026-11-11). | lbbonline, 2021-05-27, https://lbbonline.com/news/bentley-motors-inc-renames-iris-experiential-agency-of-record; https://www.creativebrief.com/agency/iris/info |
| Jack Daniel's (v0.23) | **Iris**, "the Cheil-owned agency", hired as Jack Daniel's UK digital agency for three years, 2022; later replaced ("Iris was the incumbent" when Five by Five was picked; that page is undated). | The Drum, 2022-11-01, https://www.thedrum.com/insight/2022/11/01/jack-daniel-s-plans-double-down-live-music-activations-with-iris-appointment; https://www.mediapost.com/publications/article/397556/jack-daniels-picks-five-by-five-as-uk-digital-soc.html |
| Eucerin (v0.20) | **Iris with Cheil Brazil, Cheil Chile and Cheil UAE** appointed lead **search** (SEO, PPC) partners for Beiersdorf's "skincare brands including NIVEA and Eucerin" in LATAM, Brazil and MENAT, 2024; Iris "currently handles the Beiersdorf search business in Europe and North America" (undated page); Beiersdorf is listed among Iris's clients on Iris's agency profile (read 2026-11-11). | lbbonline, 2024-12-19, https://lbbonline.com/news/beiersdorf-appoints-iris-worldwide-and-cheil-agencies-as-lead-search-partners-for-emerging-markets; https://www.mediapost.com/publications/article/402029/iris-worldwide-adds-to-beiersdorf-portfolio-wins.html; creativebrief (above) |
| Denon (v0.19) | Owned by Harman International (Samsung) since 2025-09-23 (of record). | Harman release of record (above) |

Agency membership: Iris is "the Cheil-owned agency" (The Drum, 2022-11-01); McKinney and Barbarian are "part of the Cheil Agency Network" (https://www.agencycompile.com/agencies/mckinney, https://agencycompile.com/agencies/barbarian; neither client list names a registry brand). Same owner, not named in any agency source opened (not flagged; listed for the pre-registrant): Cadillac and the discontinued Pontiac, Oldsmobile and Saturn (General Motors); La Prairie (Beiersdorf); Woodford Reserve (Brown-Forman); Rolls-Royce (BMW Group); Volkswagen and Porsche (Volkswagen Group).

**Supply relationships beyond v0.22's record** (not flagged; v0.22's handling applies: disclosed, non-competitive, no restriction on registry composition, as v1.10 DEVIATIONS Entry 2 ruled for supply relationships; listed for the pre-registrant): **Tesla** — "Samsung Electronics has entered into a $16.5 billion contract for supplying semiconductors to Tesla" (AI6 chips; effective 2025-07-26 to 2033-12-31), larger than the "tangential" exposure of v0.22's record (NBC News, undated page, https://www.nbcnews.com/business/business-news/elon-musk-confirms-tesla-signed-16point5-billion-chip-contract-samsung-rcna221512); **Hyundai** — Samsung SDI "has signed its first supply agreement with Hyundai Motor Co.", a seven-year battery deal (KED Global, 2023-10-23, https://www.kedglobal.com/newsView/ked202310230001).

**Samsung-affiliated retail** (general disclosure, not a per-brand flag; listed for the pre-registrant): Hotel Shilla "is an affiliate of Samsung" and a "South Korean operator of luxury hotels and duty-free shops" (https://en.wikipedia.org/wiki/Hotel_Shilla); Moodie Davitt reports (undated page) Shilla's acquisition of a 44% stake in The DFASS Group, which holds "distribution agreements with brand owners for liquor, beauty and watches" (https://moodiedavittreport.com/korean-travel-retail-powerhouse-shilla-to-acquire-44-stake-in-dfass/); no registry brand is named and the stake's current status was not checked. Duty-free shops sell brands of several registry categories among many others; a retail channel is not treated as a tie.

**Korean distribution by Samsung C&T: no registry brand found.** Sources: LABEL C's brands (Absolution, Le Fournier, Maison Louis Marie, Allure Korea 2020-04-10; Maison Louis Marie, J.Hannah, Bamford, Allure Korea 2024-04-16; Bamford, Maison Louis Marie, Samsung C&T newsroom 2020-11-25, https://news.samsungcnt.com/en/features/fashion/2020-11-fashions-expansion-lifestyle-label-curated-clean-beauty/; Ellis Brooklyn, Asia Economy 2022-12-28, the tie v0.63 records); LABEL C withdrawn after four years (Dealsite, 2025-03-17, https://dealsite.co.kr/articles/138084); Maison Louis Marie at LABEL C and SSF Shop, Astier de Villatte and Frédéric Malle at 10 Corso Como Seoul (Seoul Shinmun, 2023-12-28, https://m.seoul.co.kr/news/2023/12/28/20231228500054); the division's 2026 portfolio (Sandro, Maje, Claudie Pierlot, Fursac, Margaret Howell, Fitflop and its own brands; no beauty brand) (CEO Score Daily, 2026-10-12, https://ceoscoredaily.com/page/view/2026101215473529793); searches for the Korean distribution of the registry's smaller beauty brands (Augustinus Bader, Tower 28, Glossier and goop paired with Samsung C&T; Charlotte Tilbury, Hourglass, Chantecaille, Laura Mercier, Rare Beauty, Haus Labs, Pat McGrath Labs and Huda Beauty by their Korean names) showed no Samsung-affiliate relationship; they did not establish each brand's Korean distributor. MAC Cosmetics' Korean site is operated by 이엘씨에이한국(유), the Korean entity of its owner (https://www.maccosmetics.co.kr/, re-opened for the alias check).

**All 112 units.** Owner as found (source key below; "not established" = no owner source opened in r3) and the Samsung-group tie. "No tie found" = no tie appeared in the sources checked (string screen; Samsung C&T Korean-distribution sources; Cheil-network sources; Samsung-affiliated retail; supply sources).

| v0.19 headphones | Owner as found | Tie |
|---|---|---|
| Audeze | Sony Interactive Entertainment (agreement to acquire, 2023) [SIE] | no tie found |
| Audio-Technica · Beyerdynamic · Dan Clark Audio · Final Audio · Focal · Grado · HiFiMan · Koss · Meze · Sennheiser · Spirit Torino · Stax · ZMF Headphones | not established | no tie found |
| Sony | the brand's own group (not separately sourced) | no tie found |
| **Denon** | Harman International (Samsung) since 2025-09-23 [H] | **ownership (of record)** |

| v0.20 skincare | Owner as found | Tie |
|---|---|---|
| Estée Lauder · La Mer · The Ordinary | The Estée Lauder Companies [ELC] | no tie found |
| Lancôme · SkinCeuticals · La Roche-Posay · CeraVe | L'Oréal [LOR] | no tie found |
| Dior Beauty | LVMH (Parfums Christian Dior) [LVP] | no tie found |
| Chanel Beauty | Chanel (v0.63 Entry 0 record) | no tie found |
| La Prairie | Beiersdorf [BDF] | no tie found (owner is an Iris client; La Prairie not named) |
| **Eucerin** | Beiersdorf [BDF] | **agency (search): Iris and Cheil, 2024** |
| Clé de Peau Beauté · Drunk Elephant | Shiseido [SHI] | no tie found |
| Rhode | e.l.f. Beauty (acquired, 2025) [ELF] | no tie found |
| Fenty Skin | not established (LVMH lists "Fenty Beauty by Rihanna", not Fenty Skin) [LVP] | no tie found |
| Cetaphil | Galderma [GAL] | no tie found |
| Sisley · Rare Beauty · Goop · Glossier · Augustinus Bader · Tower 28 · Paula's Choice · Bioderma | not established | no tie found |

| v0.21 cosmetics | Owner as found | Tie |
|---|---|---|
| MAC Cosmetics · Bobbi Brown · Tom Ford Beauty | The Estée Lauder Companies [ELC] (MAC's Korean site: 이엘씨에이한국(유) [MACKR]) | no tie found |
| NARS | Shiseido [SHI] | no tie found |
| Giorgio Armani Beauty · Maybelline · L'Oréal Paris · NYX Professional Makeup | L'Oréal [LOR] | no tie found |
| Fenty Beauty | LVMH maison "Fenty Beauty by Rihanna" [LVP] | no tie found |
| e.l.f. Cosmetics | e.l.f. Beauty [ELF] | no tie found |
| Hourglass · Chantecaille · Laura Mercier · Rare Beauty · Haus Labs · Pat McGrath Labs · Charlotte Tilbury · Huda Beauty · Kylie Cosmetics · Anastasia Beverly Hills · CoverGirl · Revlon · Wet n Wild · Milani Cosmetics | not established | no tie found |

| v0.22 automotive | Owner as found | Tie |
|---|---|---|
| **Chevrolet** | General Motors [GM] | **agency: Cheil Worldwide (GM Korea), 2017**; supply: none of record |
| Cadillac · Pontiac (last built 2010) · Oldsmobile (discontinued 2004) · Saturn (defunct 2010) | General Motors [GM] | no tie found (owner is a Cheil client; these brands not named) |
| **Bentley** | Volkswagen Group [VW] | **agency: Iris, 2021–2024 (Americas experiential)**; supply of record (v0.22) |
| Porsche · Volkswagen | Volkswagen Group [VW] | supply of record (v0.22); no other tie found |
| **BMW** | BMW Group [BMW] | **agency: Iris Culture, 2018 (UK consumer PR)**; supply of record (v0.22) |
| Rolls-Royce | BMW Group [BMW] | no tie found (owner's other brands served by Iris in 2018) |
| Mercedes-Benz | not established | supply of record (v0.22); no other tie found |
| Tesla | not established | supply: of record as "tangential" (v0.22); r3 found Samsung Electronics' $16.5 billion chip contract (2025–2033) [NBC] |
| Polestar | not established | supply of record as "tangential" (v0.22); no other tie found |
| Hyundai | not established | supply: Samsung SDI battery agreement, 2023 [KED] (not in v0.22's record) |
| Jaguar · Rivian · Lucid · Fisker · Toyota · Honda · Ford · Nissan · Plymouth · Mercury | not established | no tie found |

| v0.23 spirits | Owner as found | Tie |
|---|---|---|
| Johnnie Walker · Lagavulin · Casamigos | Diageo [DIA] | no tie found |
| Hennessy | LVMH (Wines & Spirits maison) [LVW] | no tie found |
| **Jack Daniel's** | Brown-Forman [BF] | **agency: Iris, 2022 (UK digital; since replaced)** |
| Woodford Reserve | Brown-Forman [BF] | no tie found (owner's Jack Daniel's served by Iris) |
| Patrón · Grey Goose · Bacardi · Bombay Sapphire | Bacardi Limited [BAC] | no tie found |
| Jameson · Redbreast · Monkey 47 · Del Maguey | Pernod Ricard [PR] | no tie found |
| Hendrick's · The Balvenie | William Grant & Sons, "a family-owned company" [WG] | no tie found |
| Rémy Martin | Rémy Cointreau [RC] | no tie found |
| Nikka | Asahi Group Holdings [NIK] | no tie found |
| Clase Azul · Fortaleza · Compass Box · Fernet-Branca · St. George Spirits · Mezcal Vago | not established | no tie found |

Source keys (all read 2026-11-11): [H] Harman release of record (above); [SIE] Business Wire, 2023-08-24, https://www.businesswire.com/news/home/20230824336695/en/Sony-Interactive-Entertainment-to-Acquire-Audeze-a-Leader-in-Audio-Technology-and-Developer-of-Award-winning-Headphones-for-Gaming; [ELC] https://www.elcompanies.com/en/our-brands; [LOR] L'Oréal Shareholder Guide 2026/2027, "Our portfolio of 40 global brands", https://www.loreal-finance.com/eng/shareholders-guide-2026/en/article/12/; [LVP] https://www.lvmh.com/en/our-maisons/perfumes-cosmetics; [LVW] https://www.lvmh.com/en/our-maisons/wines-spirits; [SHI] https://corp.shiseido.com/en/brands/; [BDF] https://www.beiersdorf.com/brands; [GAL] https://www.galderma.com/our-brands; [ELF] ABC News, 2025-05-28, https://abcnews.com/style/story/hailey-bieber-closes-1b-rhode-deal-elf-beauty-122287153; [MACKR] https://www.maccosmetics.co.kr/; [GM] https://en.wikipedia.org/wiki/General_Motors; [VW] https://en.wikipedia.org/wiki/Volkswagen_Group; [BMW] https://en.wikipedia.org/wiki/BMW; [NBC] and [KED] as above; [DIA] https://www.diageo.com/en/our-brands/brand-explorer; [BF] https://www.brown-forman.com/brands/; [BAC] https://www.bacardilimited.com/our-brands/; [PR] https://www.pernod-ricard.com/en/brands; [WG] https://en.wikipedia.org/wiki/William_Grant_%26_Sons; [RC] https://www.remy-cointreau.com/en/brands/; [NIK] https://en.wikipedia.org/wiki/Nikka_Whisky.

**Handling (proposed; listed for the pre-registrant, §9 of the r3 draft).**
1. **New ties handled like Denon.** Chevrolet, BMW, Bentley, Jack Daniel's and Eucerin stay in the registry, in coding and in every primary statistic and verdict (the comparison with English t₄ needs the same 112 units). A check without them is added: sensitivity **S-COI** removes the six units with a tie (Denon and these five; `params_v0_62.COI_FLAGGED`) from H_Lang_Presence in each language, beside S-Denon and S-Headphones; it never changes a verdict; if a primary verdict differs under S-COI, the paper reports both in its abstract (as default (3) of 2026-11-10 does for S-Denon and S-Headphones). Implemented in `score_v0_62.py` (unit-tested).
2. **Supply relationships** (Tesla, Hyundai): v0.22's handling (disclosed; no restriction); not in S-COI unless the pre-registrant adds them (a one-line change of `COI_FLAGGED`).
3. **Retail** (Hotel Shilla's duty-free business; DFASS): disclosed generally in the Declarations; no per-brand flag.
4. **Declarations.** The pre-registration's §COI keeps the v0.19 and v0.22 wording of record and adds the agency ties, the supply relationships and the retail channel (r3 draft §10). Samsung, Cheil and Iris are named only there and in this log.
5. **Independence rule** unchanged: no unit is focal; no lesson is addressed to a brand; no brand, agency or Samsung company has been or will be contacted.


### Part G — r3 update (2026-11-12): the pre-registrant's decisions (ex ante, before any study call)

- **Handling of Part F decided** (pre-registrant, 2026-11-12, 00:48 CT, "as you suggest"; pre-registration §9 item 8): the default as proposed, the programme's Cheil/Iris option (b). Chevrolet, BMW, Bentley, Jack Daniel's and Eucerin stay in every analysis, as Denon does, and every Presence result is also reported without them and Denon (S-COI, 106 units; `params_v0_62.COI_FLAGGED` unchanged). Tesla and Hyundai (supply) and Hotel Shilla (retail) stay disclosed, not flagged.
- **Brand questions** (§9 item 7 (b), same decision): the 88 yes/no brand questions of v0.19–v0.22 (block 4) are collected last; the v0.23 open brand questions (block 5) are not. No registry unit is added or removed; the COI handling above applies unchanged to block 4's descriptive.
- **Pre-lock corrections (coordinator, 2026-11-12; pre-registration §11, r3 update, item 5).** (a) Chinese yes/no answers: the mapped word is set off by a space so that v0.20–v0.22's certified parser reads 否 / 不是 / 不 as No, as §4.4 states (r3's mapping left them as non-answers while 是 was read as Yes); Spanish, Korean and v0.19 unchanged. (b) The acquisition records Claude Fable 5.2 batches in flight and recovers them before any new request (ported from v0.42 C26 (ii)). Neither changes a hypothesis, test, threshold, unit set, model, prompt or analysis.


---

## Entry 1 — Fake-SDK dry run re-run on the lock day: figures near the pause and the stop vary between runs (written 2026-11-12, after the lock; a record, no change to the design)

The pre-registration's r3 update of the fake-SDK dry run (§7.6) records the adversarial scenario of `prereg/dry_run_fake_sdk_v0_62_r3.txt` and states that exact figures vary slightly between runs near the pause and the stop (three parallel workers). Two re-runs of `osf/v62/scripts/_dry_run_fake_sdk_v0_62.py` on 2026-11-12 (05:43 and 05:44 CT, before the lock; same code and fakes; outputs kept in the runner's lock-preparation folder, not in the repository) show the size of that variation:

| Stage of the adversarial scenario | Recorded (r3 file) | Re-run 1 | Re-run 2 |
|---|---|---|---|
| Projection pause after block 1 | $35.80 × 3.0975 = $110.90 > $80 | same | same |
| $80 pause inside block 3 (spend after the stage) | $80.86 | $81.51 | $81.68 |
| $100 stop inside block 3 (spend after the stage) | $98.93 | $98.86 | $98.92 |
| Further `--collect` (re-run pass) | sends nothing | sends nothing | sends nothing |
| Yes/no lines written | 0 | 0 | 0 |

The pause and the stop fire in every run. The spend at which the pause fires moves by under $1 because the three workers finish their requests in a different order; the $100 rule holds (the stop comes before $100 and the re-run pass sends nothing). No locked file, threshold or rule changes.


---

## Entry 2 — Native checks replaced by an independent AI translation and alias check (written Sat 21 November 2026, after the lock, before any study call; a deviation)

**Type:** post-lock deviation from PRE_REGISTRATION §3.2 step 3 (native check), §3.4 (status), §4.2 (aliases "flagged for the native check"), §8 limitations 1 and 7, §9 item 4 and the "Before the lock" line of §11. Decided by the pre-registrant's standing rule of Sat 2026-11-21, 8:42 am CT ("I don't want to check anything by hand"): no manual check by the pre-registrant is planned; each one is replaced by an independent AI check stated before data. Written by the runner. **No study call has been made**; no answer, code or score exists. The locked files (`prereg/LOCK_MANIFEST_v0_62.sha256`, 73 files) are not modified; the probe files keep their SHA-256 and no question changes.

**Record before this entry.** No native check took place before the lock of 2026-11-12: no reviewer record for Spanish (the pre-registrant), Korean or Chinese (student volunteers) is in the repository, and none is recorded in STATUS.md. Under §3.2 step 3 ("Fallback, stated now") every language is therefore a fallback language, whose translations are "checked by back-translation only — an independent back-translation made in a fresh session that is given only the target-language file". That independent back-translation is not in the repository either (the r2 back-translations are by the forward translator, "not independent", §3.2 step 2). This entry carries out the fallback with a model of another provider and adds a bilingual check and an alias check. The student-volunteer route is not used after the lock: the runner contacts no one, and a check arriving now through the pre-registrant would be the manual step the rule removes.

**Checkers (stated now, before data).** The forward and back translations and the alias table were made by Claude Opus 5.5 (Anthropic). The checks use other providers:
- **C1, independent back-translation and C2, bilingual review:** **GPT-6 Astra** (`gpt-6-astra`, OpenAI).
- **C3, coding of C1 against the English source:** **Gemini 4 Argon** (`gemini-4-argon`, Google).
- **C4, alias check:** GPT-6 Astra.
Model IDs, status and prices from `osf/v45/scripts/budget_v0_45.py` (branch v0.45; vendor pages read 2026-11-10/11/12: gpt-6-astra "Our most capable model", no deprecation, $10 / $50 per 1M tokens; gemini-4-argon GA since 2026-10-13, $2 / $10 through Nov 30, $4 / $20 from Dec 1) and this pre-registration's §5.3 panel. They are each provider's newest generally available flagship on those pages (GPT-6.1 Sol is a lower-cost tier; Gemini 4 Carbon is GA on Google Cloud only for verified enterprise customers in select regions; v0.45 log, 2026-11-12). Both are also measured models of this study; neither sees an answer (the checks run before collection). Settings: provider defaults (no temperature, top_p or reasoning effort sent), no tools, standard API, one request per call below, a failed or unparseable reply re-sent once. The runner re-reads both model pages on the day and records them.

**What each check sees (blindness).**
- **C1** (one call per language): only the target-language file's items (30 Phase B questions, 5 Phase A templates, 15 v0.23 labels; 50 items), item IDs renumbered at random (seed 20261121), with the instruction "translate literally into English". No English source, no notes, no back-translation, no item tags.
- **C2** (one call per language): the English source item and the target item side by side, the §3.3 checklist in plain words and the language variety of §3.2 step 1. Not Claude's back-translation, codes or notes. Reply per item: equivalence (equivalent / minor drift / meaning change), naturalness (natural / acceptable / unnatural), checklist flags §3.3 items 1–3 (category scope, speech act and format, anything added or removed) and one sentence of reason.
- **C3** (one call per language): the English source and C1's back-translation only (not the target text, not C2's reply, not Claude's codes); reply per item: equivalent / minor drift / meaning change, with a reason.
- **C4** (one call each for Korean and Chinese): every alias row with status UNCONFIRMED or PARTLY in `translations/brand_aliases_v0_62_r2.csv` (Korean 88 rows: 84 unconfirmed, 4 partly; Chinese 44 rows: 41 unconfirmed, 3 partly): the registry name, the category and the alias, without the runner's check source or status. Reply per alias: standard / acceptable variant / not used for this brand / unknown, and whether the alias is also a common word.
The instruction texts and reply schemas are frozen in `osf/v62/scripts/ai_check_v0_62.py`, written and tested on fakes before the first check call; its SHA-256 is added to this entry as a dated addendum before that call.

**When.** Between this entry and 2026-11-28 23:59 CT, before the collection window (2026-11-29 00:00), and never while another paid run is in progress on the Mac (the own-category collection slot inside Nov 22–28; the Sentiment archive judge run).

**What is compared (per language).**
1. Equivalence, three codes, on the 50 items: Claude's r2 code vs C2, Claude vs C3, C2 vs C3: agreement % and Cohen's kappa for each pair (weighted kappa with linear weights reported beside it, the codes being ordered). An item is **flagged** if C2 or C3 codes it "meaning change", **strictly flagged** if both do.
2. Naturalness (C2): counts per code, descriptive only.
3. Checklist flags (C2): counts per §3.3 item, descriptive; each flag listed with its reason.
4. Aliases (C4): counts per code; agreement of C4's "standard or acceptable variant" with the runner's CONFIRMED/PARTLY rows is not computed (C4 sees only unconfirmed and partly rows); the share of checked aliases coded "not used for this brand" is reported per language.

**Decision rule on disagreement (no human adjudication; fixed now).**
- (a) **No probe, template, label or alias changes** after the lock on the check's word: the probe files and the alias table stay as locked, so the comparison with English t₄ keeps its stimulus and its coding.
- (b) **New sensitivity S-Trans** (per language; reported beside every confirmatory test, never changing a verdict): every statistic recomputed without the Phase B questions **flagged** in that language, with the English t₄ comparator recomputed on the same reduced question set; a second line without the **strictly flagged** ones only. If a PRIMARY verdict (H_Lang_Presence) differs under S-Trans, the paper reports both in its abstract, as for S-Denon, S-Headphones and S-COI (§7.5). A flagged Phase A template sends that language's block-4 recognition descriptive into a "translation flagged" footnote.
- (c) **New sensitivity S-AliasAI** (Korean, Chinese): coding re-run with the aliases C4 codes "not used for this brand" switched off (as S-Alias switches off the collision-prone aliases); reported beside H_Lang_Presence; the same abstract rule as (b).
- (d) The S-Trans and S-AliasAI code (`score_v0_62.py` parameters, unit tests on fakes) is committed before the first study call, with its commit named in a dated addendum to this entry; no confirmatory statistic, threshold or unit set changes.
- (e) If more than 6 of the 30 Phase B questions (20%) in a language are strictly flagged, the runner posts the list to the pre-registrant on the control panel before 2026-11-28 as a **decision** (collect as locked, with S-Trans; or a re-lock r2 of that language's probe file before the window, which would be a new pre-registration revision). It is a decision, not a check: nothing is read or verified by hand.

**Cost and cap.** Central about $3.40 and high about $6.70 for all three languages (C1 about 4,500 input / 6,000 output tokens central, 13,000 output high, per language; C2 about 8,000 / 8,000, high 15,000; C3 on Gemini 4 Argon about 8,000 / 3,000, high 10,000, at the December price; C4 about 4,000 / 6,000, high 14,000, per language). **Hard cap $8**, from recorded usage; the check stops before a call whose worst case would pass it. The locked acquisition guard (§6.5, $80 pause, $100 stop) counts acquisition calls only and is not changed, so in the worst case the paper's paid total is the acquisition spend plus at most $8. The paper's cost section reports the two separately and their sum.

**Limits (stated now; the paper's §8 limitation 1 will read accordingly).** 1. **No human check.** No native speaker reviewed any language; naturalness and equivalence were judged by AI models only. The paper states, for each language, that its questions were model-translated (Claude Opus 5.5) and checked by an independent back-translation (GPT-6 Astra, from the target text only), coded against the source by a third model (Gemini 4 Argon), and by a bilingual model review (GPT-6 Astra), without native review. 2. Agreement between models measures whether instruments agree, not whether a native reader would; shared model biases (for example toward literal renderings) are not detected. 3. GPT-6 Astra does both C1 and C2 (separate calls; C2 does not see C1); C3 is the only check from a third provider. 4. C4 tests whether an alias is a used name, not whether models' answers will use it; Han-script and Hangul forms the runner did not list stay unmatched (§8 limitation 7). 5. S-Trans removes questions, so it also changes the item set behind each unit's π̂; it is a robustness reading, not a corrected estimate. 6. The two checkers are measured models of this study (they see translations, never answers).

**Lock record.** This entry is appended after the tag `v0.62-prereg-r1` (lock commit e449b6c, anchor 7eef82c) and Entry 1; `prereg/LOCK_MANIFEST_v0_62.sha256` and `anchor/osf_anchor_v0_62.json` keep the tag-tree hash of this file and are not regenerated. Not pushed and not deposited on OSF by this lane.

**Approval (Sat 21 November 2026, ~9:30 am CT):** the pre-registrant approved the check's spend of up to US$8 outside the acquisition guard ("yes can spend that go ahead continue"); the paper's cost section reports acquisition and check spend separately and their sum (worst case US$108).

**Addendum (Sat 21 November 2026, ~10:00 am CT; before the first check call; written by the runner).** The check is written and tested on fakes; **it has not been run** (no check call, no model check call; nothing paid). Commit `d75ff81` (branch `v0.62-nohand`) adds:
- `osf/v62/scripts/ai_check_v0_62.py`, SHA-256 `e57551f44fed63bf1808b8368b1f66b391786188a7a7cae6faa2c042ef82c0d7`. Its `--run` refuses unless this entry names that SHA-256 (it now does), and also on or after 2026-11-29 00:00 CT, if any study answer file exists, if a frozen file differs, without a `--check-models` record of the same US Central day, or while another paid run is in progress on the Mac.
- Frozen instruction texts and reply schemas in `osf/v62/ai_check/` (the script holds their SHA-256 and every mode refuses if one differs): `c1_instruction.txt` `03b5c2828e81a518bff87fe092ce37f248c4407d539e1bb1e500526b3267f159`; `c2_instruction.txt` `0dea6df1f3a03833eca35e630a80cf0b5bc622e1c0d013e2d926f8a1bfd0f9b6`; `c3_instruction.txt` `98b673f59b8a029f1879e4cf6a2f99cd8387dd16b558519f161cc21ed02cca87`; `c4_instruction.txt` `938e39ea4acc137259307f19c94026839f66e38719a5c174a2412b6b28bc34a7`; `c1_schema.json` `5cffb945c35bbd4b8db9b2f1553d38f8b880691a8dc13d0e0539dad153cd940a`; `c2_schema.json` `9889b5380de4cb2c0b8fda34c7ab9d6ac796985929ae1a744688003d49189591`; `c3_schema.json` `77fffc84618b74322e77623dfc741b0692b9de0718d22a33ca4d5fd83af676c9`; `c4_schema.json` `4a9db7985fab3b7061fe528557761d21c9fcea5ec276537654b45678d75c791e`; `check_params.json` (seed, cap, models, language varieties, C4 category names) `6467489b542537df03014044f465993b0644451fda73eb196e853967df9808cb`.
- **S-Trans and S-AliasAI code (item (d)):** commit `d75ff81`, `osf/v62/scripts/score_ai_sens_v0_62.py`, SHA-256 `b328995cad2d3989e28fa63a07b235f354fc41c1e05c3ad253c3055ceef9642d`; tests `tests/test_score_ai_sens_v0_62.py` (14) and `tests/test_ai_check_v0_62.py` (34); the v0.62 suite runs 154 tests, all passing. **One difference from the wording of (d):** the parameters are not written into `score_v0_62.py`, because that file is one of the 73 files of the lock manifest and this entry keeps the locked files unmodified. The new module imports `score_v0_62` unchanged and gives its `score()` the keyword parameters `s_trans` (with `en_B`, t₄'s coded English Phase B rows, for the English comparator on the reduced question set) and `s_alias_ai`. With them left out it returns `score_v0_62.score()`'s own result (byte-identical JSON under headphones options A, B and C, tested); with them it only adds the key `sensitivities_ai_check`. No confirmatory statistic, threshold, seed or unit set changes; `score_v0_62.py` keeps its locked SHA-256 (tested against the manifest). Under S-Trans a category that loses q of its six questions runs the transcribed kernels with F = 6 − q; they equal the locked kernels at F = 6 (tested). H_Lang_Rank under S-Trans needs v1.14's R* on the reduced set and otherwise reads NOT TESTED.
- **Fixed in the code (read with this entry):** C1 ids `i01`–`i50` come from one `random.Random(20261121)` that shuffles ES, then KO, then ZH, and the items are sent in the order of their new ids. C2 and C3 use the same ids. Call order: per language C1, C3, C2; then C4 KO and ZH. A reply counts if it contains a complete JSON object with exactly one entry per id sent and codes from the schema (text around it is ignored); otherwise it is re-sent once (at most two requests per call, counted across runs). The worst case reserved before each request is input = the prompt's UTF-8 bytes + 512 tokens at the higher dated price, and output = 16,384 tokens (GPT-6 Astra) or 2 × 16,384 (Gemini 4 Argon, output plus thinking). A request without recorded usage is charged its worst case. Dry run: central $3.43 and high $6.75 (this entry's figures); $9.59 if every call ran to its output cap once, so the $8 stop can bind only well above the high estimate. C4 sends 94 Korean and 48 Chinese aliases (all aliases of the 88 and 44 rows). **The 15 v0.23 labels carry no Claude r2 code** (the r2 review codes the 30 + 5 items only), so the Claude-vs-C2 and Claude-vs-C3 comparisons run on 35 items per language; C2 vs C3 runs on all 50.
- OSF: this file, the script, the sensitivity module, the two test files and `ai_check/` are deposited at `osf.io/ec6wh` under `v62/`, at their repository paths below `osf/v62/`.

**Addendum 2 (Sat 21 November 2026, ~10:45 am CT; before the first paid check call; written by the runner).** The free `--check-models` lookup failed twice for Gemini 4 Argon with "RuntimeError: Cannot send a request, as the client has been closed." (google-genai 2.3.0 closes a client created inline in the same expression before its request is sent; both failed records are kept in `ai_check/results/`). One line of `check_models()` was changed so the client is held in a variable before `models.get` is called; nothing else in the script changed (no instruction, schema, id order, guard, price or cap; the paid sending path already holds its client in `acquire_v0_62.call_google_current` and is untouched). The script's SHA-256 is now `fdbdaf647c4d37e34bb13f3a13e66b3008d5e88f5badeeea68dbf428f87ebe38`, which replaces the one named in the first addendum (`--run` refuses unless this entry names the current SHA-256). The re-run lookup found both models (`gpt-6-astra`; `models/gemini-4-argon`, display name "Gemini 4 Argon", version 3.0) and is recorded as `ai_check/results/model_check_20261121T162814Z.json`. No check call or paid call had been made before this addendum.

Also in Addendum 2: once a same-day model check existed, the test `test_run_refused_without_addendum_sends_nothing` no longer reached the refusal it names, because it read the live addendum state instead of fixing it; it now sets "addendum does not name the script" explicitly (`tests/test_ai_check_v0_62.py`, SHA-256 `3b0d4aea84e16e0753921e467de9e5f89a8408ad02e86652a36e3b383f052959`). The v0.62 suite runs 154 tests, all passing. No test of a guard, price or cap was weakened.


---

## Entry 3 — Collection window start moved from 2026-11-29 to 2026-11-25 (written Tue 24 November 2026, about 11:45 pm CT = Wed 25 November 2026, 05:45 UTC; dated Wed 2026-11-25; after the lock, before any study call; a deviation)

**Type:** post-lock slip of the collection window under PRE_REGISTRATION §5.5 ("a slip needs a DEVIATIONS entry first"; r1 §5.5 "Slip": "A DEVIATIONS entry naming the new dates and the reason, committed before the first call; the budget guard and 72-hour rule unchanged"). Approved by the pre-registrant on Tue 24 November 2026 at 10:45 pm CT ("Ok"). Written by the runner. **No study call has been made**; no answer, code or score exists (`osf/v62/data/` does not exist when this entry is written).

**The change (only this).** Window start **2026-11-29 → 2026-11-25** (US Central). The window is now **2026-11-25 .. 2026-12-02** US Central, inclusive; the end date, Wed 2026-12-02, is unchanged.

**How it is applied (locked files keep their bytes).** `WINDOW` lives in `osf/v62/scripts/params_v0_62.py`, one of the 73 files of `prereg/LOCK_MANIFEST_v0_62.sha256` (SHA-256 `dc7a07dcef797fe04ba83a319e97de026391c14e9400e7b01cfa71d6b6e4016e`). It is **not edited**. The locked acquisition script already carries the post-lock route for a slip: `acquire_v0_62.py --collect --window 2026-11-25 2026-12-02 --deviation-entry 3`. `declared_window()` refuses unless this file has a heading `## Entry 3` naming both dates and the window passes `params_v0_62.validate()` (no overlap with the 2026-11-17..21 blackout); `record_window()` writes the window used and this entry's number into `osf/v62/data/v62_budget_state.json`, which MC_Window reads. No script, test, parameter or threshold is changed. The dry run (`--dry-run`) still prints the parameter's 2026-11-29 date, because it reads `params_v0_62.WINDOW`; the collection uses the declared window.

**Unchanged, as locked:** every call within 72 hours of the first recorded call (`MAX_SPAN_HOURS = 72`; no request at or after the earlier of the window end and first call + 72 h); the 2026-11-17..21 blackout; one paid collection at a time on the Mac (`other_collections()` refusal); collection before t₅ (2026-12-03); panel and call settings (Claude Fable 5.2 via Message Batches, GPT-6 Astra and Gemini 4 Argon synchronous; S0, no tools, provider-default sampling, 16,384-token cap); probe files and prompts; block order (blocks 1–3, the three Phase B runs, then block 4, the 88 yes/no brand questions, last; block 5 off, `BRAND_EXTRAS = False`); the projection pause after block 1, the $80 pause and the $100 stop, from recorded usage; the prereg-tag and anchor guard; coding, gates, scoring, sensitivities (including Entry 2's S-Trans and S-AliasAI) and every hypothesis, test and threshold.

**Reason (for the record).** 2026-11-29 was chosen only so that this collection would come after v0.44's booking of the Mac (2026-11-24..28, r1 §5.5). v0.44 finished early, so the Mac is free now. The guard prices each request at the UTC date it starts (§6.1, §6.5 rule 1); Gemini 4 Argon costs $2 / $10 per 1M tokens through 2026-11-30 and $4 / $20 from 2026-12-01. Under the 72-hour rule a collection whose first call is on 2026-11-25 ends by Sat 2026-11-28, so every Gemini 4 Argon request is billed at the November price; a start on 2026-11-29 could run into December prices. Block 5 stays off, so the v0.23 recognition judge (Claude Sonnet 4.5, retiring 2026-11-30) is not used. The earlier start makes no other difference to the design; the projection pause uses the November ratio (3.0975) when block 1 starts in November, as the locked code does.

**Lock record.** Appended after Entries 1 and 2; `prereg/LOCK_MANIFEST_v0_62.sha256` and `anchor/osf_anchor_v0_62.json` keep the tag-tree hash of this file and are not regenerated. This entry is committed, pushed and deposited on OSF (`osf.io/ec6wh`, `v62/`) before the first call.


---

## Entry 4 — S-COI ran on 107 units, not 106: Jack Daniel's left in by a key mismatch; the 106-unit S-COI reported beside it (dated Wed 2026-11-25; written after the one scoring run, commit 262464d; a record and an added sensitivity)

**Type:** post-scoring record of a bug in the locked sensitivity S-COI (PRE_REGISTRATION §7.5, §9 item 8; DEVIATIONS Entry 0, Parts F–G), with a corrected sensitivity reported beside the as-run one. Approved by the pre-registrant: "Pablo, Wed 2026-11-25 9:40 am CT, control chat: Ok to all". Written by the runner. **The locked verdicts stand as scored**; no locked file is modified (`score_v0_62.py` keeps SHA-256 `fe8ce8ea…`, `params_v0_62.py` keeps `dc7a07dc…`, as in `prereg/LOCK_MANIFEST_v0_62.sha256`).

**The bug.** S-COI is defined as the primary H_Lang_Presence test without the six units with a Samsung-group tie (106 units). `params_v0_62.COI_FLAGGED` names the v0.23 unit by brand name, `("v0.23", "Jack Daniel's")`, while the English t₄ table (`v42_brand_table.csv`) and the v0.62 coded tables key v0.23 units by registry id (S01–S24). `score_v0_62.unit_set(..., "S-COI")` therefore did not find Jack Daniel's (registry id **S03**, `osf/v23/scripts/score_v0_23.py`) and removed only five units: the as-run S-COI in `v62_verdicts.json` has n = 107 in every language. The unit tests use synthetic brand names and did not catch it. Recorded in the scoring commit message (262464d).

**What is added (no model called).** `osf/v62/scripts/sens_coi106_en_corrected_v0_62.py` (SHA-256 `9252d95799be21a2977c8152ac8583ed8dfcb18b7ae1a11d7037a458145310f2`) imports the locked modules unchanged. It first re-runs `score_v0_62.score()` on the locked inputs and checks that the JSON equals `v62_verdicts.json` byte for byte (it does), then maps `COI_FLAGGED` to the table keys with v0.23's registry and recomputes S-COI on 106 units exactly as `score_v0_62.score()` computes S-COI (H_Lang_Presence `rank_test`, the primary seed per language, 10,000 permutations and bootstrap draws, `verdict_presence`, the 90% drop rule). Output: `osf/v62/data/v62_sens_coi106_v0_62.json` (SHA-256 `28bb3a746fb392b1bab8da3553cf4ddb56eb1b3a46350e447e92d6ddeaf31ea4`).

**Result (ρc, 95% bootstrap interval, permutation p; English comparator as locked).**

| Language | S-COI as run (107 units) | S-COI (106 units, Jack Daniel's removed) |
|---|---|---|
| ES | 0.9249 (0.8488–0.9556), p 0.0001, CONFIRMED | 0.9304 (0.8589–0.9594), p 0.0001, CONFIRMED |
| KO | 0.8541 (0.7372–0.9187), p 0.0001, CONFIRMED | 0.8550 (0.7375–0.9205), p 0.0001, CONFIRMED |
| ZH | 0.8020 (0.6693–0.8810), p 0.0001, CONFIRMED | 0.7999 (0.6649–0.8809), p 0.0001, CONFIRMED |

No verdict differs from the primary H_Lang_Presence verdicts (CONFIRMED in ES, KO, ZH), so the abstract rule of §7.5 is not triggered. The paper reports both S-COI lines and this entry.


---

## Entry 5 — Run wrapper for the Entry 2 sensitivities S-Trans and S-AliasAI (dated Wed 2026-11-25; written after the one scoring run, commit 262464d; a deviation in procedure only)

**Type:** post-scoring addition of a run entry point. Entry 2 (d) put S-Trans and S-AliasAI in `score_ai_sens_v0_62.py` (commit d75ff81, SHA-256 `b328995c…`, unchanged), which has functions but no run entry point, so the scoring run did not compute them (scoring commit 262464d). Approved by the pre-registrant: "Pablo, Wed 2026-11-25 9:40 am CT, control chat: Ok to all". Written by the runner. **The locked verdicts stand as scored**; no locked file and no Entry 2 file is modified.

**The wrapper.** `osf/v62/scripts/run_ai_sens_v0_62.py` (SHA-256 `07daab208cd446e377eea9c3fa76b00b4f2281a1d5b69a435e24d16efbac6e43`) only reads files and calls existing functions: (1) `--prepare-alias-ai`: `score_ai_sens_v0_62.alias_ai_aliaser()` on the archived C4 result (`ai_check/results/s_alias_ai_off_v0_62.json`), `code_v0_62.prepare_raw()` on `data/v62_raw.jsonl` with that aliaser, and v0.42's coder unchanged (judge off) on Korean and Chinese, as in `data/gates/run_v62_score.sh`; (2) `--score`: `score_ai_sens_v0_62.score()` with the archived S-Trans flags (`ai_check/results/s_trans_flags_v0_62.json`), t₄'s locked coded English Phase B rows (`osf/v42/data/coded`) as `en_B`, the locked English comparator (`v42_brand_table.csv`) and the same `--rank-status`. **No model was called**: the C1–C4 results are those archived on Sat 2026-11-21 and no new alias or translation check was needed.

**Inputs as archived.** S-Trans: no Phase B question is flagged or strictly flagged in any language (the one Chinese flag of the AI check is a v0.23 label, `label__Multi-spirit craft`, not a Phase B question; labels are outside S-Trans's question set), so both S-Trans lines run on all 30 questions. S-AliasAI: one Korean alias is coded "not used for this brand" (v0.23 Del Maguey, 델 마과이), none in Chinese. The alias occurs in no Korean answer: the re-coded tables (`osf/v62/data/s_alias_ai/ko/`, `.../zh/`, 20 files) and the prepared Korean and Chinese texts are byte-identical to the primary ones.

**Result.** Output `osf/v62/data/v62_sens_ai_check_v0_62.json` (SHA-256 `5989757708f640cf53932d34c7a1b086ef4f56ab5c104ca2a8e546956d1b2bf3`); its `tests`, `sensitivities` and `joint_reading` equal `v62_verdicts.json`. S-Trans (flagged and strictly flagged lines) reproduces every primary statistic exactly (the English comparator recomputed from `en_B` equals the table), H_Lang_Presence ES 0.9307, KO 0.8672, ZH 0.8117; H_Lang_Phi ES 0.6230, KO 0.3433, ZH 0.3304; `presence_differs` false in every language; joint reading Language-robust. S-AliasAI KO 0.8672 (0.7636–0.9245), ZH 0.8117 (0.6850–0.8852), p 0.0001, CONFIRMED, equal to the primary values. No verdict differs; the abstract rule of Entry 2 (b)–(c) is not triggered.


---

## Entry 6 — Sensitivity with the corrected English comparator (v0.42 apostrophe erratum of 2026-11-25) (dated Wed 2026-11-25; written after the one scoring run, commit 262464d; an added sensitivity)

**Type:** post-scoring sensitivity. §7.3 fixes the English comparator as v0.42's locked `v42_brand_table.csv` (SHA-256 `792e14ad…`), and the scoring used it. v0.42's erratum of 2026-11-25 (`osf/v42/ERRATUM_2026-11-25.md`) found that v0.42's coder missed typographic apostrophes in "Paula's Choice" and "L'Oréal Paris" (46 English cells) and published `v42_brand_table_corrected_2026-11-25.csv` (SHA-256 `de8559cbe21db91e8922337c7ab5bdfaa7d1d2325f6bbe0870e6abcd812a5c4d`, identical to `papers/v0_42/corrected_2026-11-25/v42_brand_table_SQ.csv` on branch t4-paper; 14 cells of these two rows differ, of which π̂ and φ at N3/S0 enter this study). The v0.62 pre-step already reads U+2019/U+2018 as an apostrophe (`code_v0_62.normalise`), so the corrected table is the like-for-like comparator; gate P2 reported the delta and did not correct it (§7.3, §9 item 6). Approved by the pre-registrant: "Pablo, Wed 2026-11-25 9:40 am CT, control chat: Ok to all". **The locked verdicts stand as scored.**

**Computed (no model called).** `sens_coi106_en_corrected_v0_62.py` (Entry 4) runs `score_v0_62.score()` unchanged with the corrected table, plus Entry 4's 106-unit S-COI on it. Output `osf/v62/data/v62_sens_en_corrected_v0_62.json` (SHA-256 `a638947314d9b630ab90d458a3586d1c91ca086e491b51e9ad2a997420178e01`).

| Test | ES locked → corrected | KO locked → corrected | ZH locked → corrected |
|---|---|---|---|
| H_Lang_Presence ρc (95% CI) | 0.9307 (0.8638–0.9588) → 0.9383 (0.8749–0.9630) | 0.8672 (0.7636–0.9245) → 0.8681 (0.7633–0.9266) | 0.8117 (0.6850–0.8852) → 0.8116 (0.6856–0.8852) |
| Δ_L (95% CI) | +0.0360 (+0.0188, +0.0554) → +0.0311 (+0.0157, +0.0478) | −0.0742 (−0.0987, −0.0509) → −0.0792 (−0.1030, −0.0565) | −0.0425 (−0.0704, −0.0142) → −0.0475 (−0.0766, −0.0182) |
| H_Lang_Phi ρc (n; p) | 0.6230 (75; 0.0001) → 0.6569 (75; 0.0001) | 0.3433 (66; 0.0045) → 0.3537 (66; 0.0039) | 0.3304 (70; 0.0054) → 0.3048 (70; 0.0089) |
| S-COI 107 / 106 units | 0.9249 / 0.9304 → 0.9329 / 0.9386 | 0.8541 / 0.8550 → 0.8549 / 0.8559 | 0.8020 / 0.7999 → 0.8015 / 0.7994 |

Presence permutation p is 0.0001 in every cell. Every verdict is the same under both comparators (Presence CONFIRMED ES, KO, ZH; Phi ES CONFIRMED, KO and ZH MARGINAL; S-Denon, S-Headphones, S-COI CONFIRMED everywhere; joint reading Language-robust). Chinese H_Lang_Phi moves closer to the 0.30 falsification threshold (0.3048) but stays MARGINAL. The paper reports the corrected comparison beside the locked one.


---

## Entry 7 — Pre-registered items the locked scorer did not compute, computed from the archived data (dated Wed 2026-11-25; written after the one scoring run, commit 262464d; added descriptive and secondary results)

**Type:** post-scoring computation of items that the pre-registration plans but that `score_v0_62.py` (the one scoring run, commit 262464d) does not compute. Approved by the pre-registrant Wed 11/25, 1:15 pm CT. Written by the runner. **The locked verdicts stand as scored** (H_Lang_Presence CONFIRMED in ES, KO, ZH; joint reading Language-robust; H_Lang_Phi ES CONFIRMED, KO and ZH MARGINAL; H_Lang_Rank NOT TESTED); `v62_verdicts.json` is not rewritten. No model or API was called and nothing was paid: only archived files were read. No locked file is modified: `git diff 262464d` is empty for the 72 files of `prereg/LOCK_MANIFEST_v0_62.sha256` other than this file, for `v62_verdicts.json` and for `data/` as scored (raw file, batches, budget state, logs, coded tables, gates), and the 72 files match their manifest SHA-256.

**Why.** The locked scorer computes the three tests, the per-category ρc, Δ_L, the uncentred value, the partition counts and S-Denon, S-Headphones and S-COI (Entries 4–6 added S-COI on 106 units, S-Trans, S-AliasAI and the corrected English comparator). It does not compute: per-model ρc (§2.2); the §2.5 category labels, the pair-of-languages ρc and the 10 largest shifts; the |ρc(φ, π̂)| flag (§2.3); MC_Served, MC_Language, MC_Script, MC_Alias, MC_Truncation as outputs (§2.8; MC_Complete, MC_Window, MC_Budget and MC_Parity are recorded in the commit messages of 37ac08b and 262464d and are recomputed here); S-Language, S-Script and S-Alias (§7.5); and the six descriptives of §2.9.

**What is added.** `osf/v62/scripts/post_scoring_planned_items_v62.py` (SHA-256 `766d803ab529993132502766043f0eb2fd3c202f419dfdfe8cfbb22220950d3c`) imports `score_v0_62`, `code_v0_62`, `params_v0_62` and `budget_v0_62` unchanged and calls their functions; v0.42's coder (`code_t4_v0_42.py`, judge off) is run unchanged as a separate process, as in `data/gates/run_v62_score.sh`. Step 0 re-runs `score_v0_62.score()` on the locked inputs: the JSON equals `v62_verdicts.json` byte for byte. `--prepare` writes two re-coded sets of the KO and ZH tables: `data/s_alias_off/{ko,zh}/` (the 13 collision-prone aliases of §4.3 off; S-Alias) and `data/latin_only/{ko,zh}/` (no alias at all; descriptive 4); 40 files. `--compute` writes `data/v62_planned_items_v0_62.json` (SHA-256 `034f46c8ec6d9f17828b38684a417dcc60a2fc60f42342b85f34ecd08e5393c7`), the summary for the paper `data/v62_planned_items_summary_v0_62.json` (`0b5429c025ea85c4a4508180850ea320d308590f926d4028d7ba87e08ec4a1dd`) and three tables `data/v62_planned_category_labels_v0_62.csv` (`db41d974…`), `data/v62_planned_top10_shift_v0_62.csv` (`f94baf26…`), `data/v62_planned_checks_v0_62.csv` (`dbe405fb…`). Tests: `scripts/tests/test_post_scoring_planned_items_v62.py` (16 tests, synthetic inputs). The v0.62 suite: 170 tests, 169 pass; the one failure is the expected one recorded at the acquisition lock (`test_ai_check_v0_62` `test_run_refused_after_window_start`: the Entry 2 guard refuses because study answer files exist).

**Readings where the text is open (chosen as closest to the text; recorded here).**
1. *Per-model ρc (§2.2).* Reading (i): x = model m's own English t₄ π̂ (t₄'s coded rows, N3 → m), y = model m's π̂ in L; reading (ii): x = the N3 English π̂ of the locked table, y = model m's π̂ in L. Both are reported as point values, like the locked per-category ρc (the text names an interval only for Δ_L).
2. *|ρc(φ_L, π̂_L)| (§2.3).* On the units with φ_L defined (the text names φ_L and π̂_L only); also shown on the 75 / 66 / 70 units of the H_Lang_Phi test.
3. *§2.5.* Δ_L per category with a 95% percentile interval from 10,000 bootstrap resamples of the category's units, seed 620131 (the seed of the locked Δ_L interval). "Moves by more than 1/6": |π̂_L − π̂_EN| > 1/6 strictly. Labels exactly as §2.5. Pair-of-languages ρc on the 112 units, with a 95% bootstrap interval and permutation p (10,000 each) using the descriptives seed 620141. Ties at the 10th largest shift are counted, not listed.
4. *S-Language, S-Script, S-Alias (§7.5).* On H_Lang_Presence, computed exactly as the locked `score()` computes S-COI (rank_test with the primary seed of each language, 10,000 permutations and bootstrap draws, `verdict_presence`, the 90% drop rule on the remaining rows). S-Language drops the Phase B answers that `code_v0_62.in_language` marks off-language (the pre-step stored this flag for every answer); S-Script drops ZH Phase B answers with any of the 24 `ZH_TRAD` characters; S-Alias re-codes KO and ZH with the collision-prone aliases off (ES has no alias, §4.2, so its tables are the primary ones).
5. *MC_Language (§2.8).* Reported on all answers per model × language (the text's unit) and on Phase B and Phase A separately.
6. *Descriptive 1.* rel1 and rel3 as v0.42 (`rel1_of`, `rel3_of`, note N8), transcribed with `score_v0_62.rho_c`; on t₄'s English rows the transcription reproduces v0.42's locked rel1 exactly for all three models.
7. *Descriptive 2.* English t₄ recognition is recomputed on the same 88 yes/no units (v0.19–v0.22) from t₄'s coded tables; v0.42's 112-unit values are kept beside it in the JSON.
8. *Descriptive 3.* Per model × question type on answered calls; English = t₄'s S0 answers of the same question types (90 category questions; the 88 yes/no questions). The measured language factor is the mean recorded cost per answered call in L over the same in English (§6.2 applied its factors to the whole per-call cost); "pooled" = the sum over the three models of the means in L over the same in English. Refusals as v0.42 note N10.
9. *Descriptive 4.* Per mentioned cell (answer × unit coded 1 in the primary coding) of KO and ZH Phase B: *Latin only* (also coded when every alias is off, and no alias of the unit occurs in the normalised answer), *native only* (not coded without aliases), *both*.

**Results (no verdict; values rounded to 4 decimals; full precision in the JSON).**

*Per-model ρc (§2.2), reading (i) / reading (ii), n = 112:* ES Claude Fable 5.2 0.9165 / 0.9012, GPT-6 Astra 0.8223 / 0.8588, Gemini 4 Argon 0.8917 / 0.8982; KO 0.8895 / 0.8605, 0.7435 / 0.7946, 0.7500 / 0.7700; ZH 0.8552 / 0.8106, 0.7189 / 0.7496, 0.7272 / 0.7252.

*|ρc(φ_L, π̂_L)| (§2.3), φ_L defined:* ES 0.0458 (n 78), KO 0.0225 (n 71), ZH 0.2371 (ρc −0.2371, n 79); on the H_Lang_Phi units 0.0693, 0.0012 (−0.0012), 0.2089 (−0.2089). **None is flagged** (all below 0.50).

*§2.5 per category (ρc; Δ_L and 95% interval; units moving more than 1/6; label):*

| | v0.19 (16) | v0.20 (24) | v0.21 (24) | v0.22 (24) | v0.23 (24) |
|---|---|---|---|---|---|
| ES | 0.9494; −0.0093 (−0.0382, +0.0197); 0; language-stable | 0.9576; +0.0517 (+0.0054, +0.1080); 3; level-shifted | 0.9390; +0.0965 (+0.0447, +0.1559); 4; level-shifted | 0.9723; +0.0023 (−0.0124, +0.0193); 0; language-stable | 0.8498; +0.0239 (−0.0046, +0.0525); 0; language-stable |
| KO | 0.9427; −0.0671 (−0.1042, −0.0301); 1; level-shifted | 0.9019; −0.0579 (−0.1111, −0.0062); 5; level-shifted | 0.7200; −0.1219 (−0.2114, −0.0394); 9; level-shifted | 0.9802; −0.0640 (−0.0872, −0.0417); 1; level-shifted | 0.8459; −0.0579 (−0.0941, −0.0262); 3; level-shifted |
| ZH | 0.9107; +0.0046 (−0.0521, +0.0579); 3; language-stable | 0.6722; −0.0177 (−0.0949, +0.0656); 8; intermediate | 0.7482; −0.1011 (−0.1867, −0.0201); 10; level-shifted | 0.9066; −0.0617 (−0.0980, −0.0270); 2; level-shifted | 0.8927; −0.0208 (−0.0525, +0.0108); 0; language-stable |

No category is language-sensitive. Pairs of languages (n 112; 95% interval; p): ES–KO 0.8544 (0.7445–0.9178; 0.0001), ES–ZH 0.8238 (0.6985–0.8991; 0.0001), KO–ZH 0.8882 (0.8033–0.9317; 0.0001). The 10 largest |π̂_L − π̂_EN| per language are in `v62_planned_top10_shift_v0_62.csv` (ES: 1 further unit tied with the 10th; KO: 2; ZH: 0); in ES the two largest are L'Oréal Paris and Paula's Choice, the two units of v0.42's apostrophe erratum (Entry 6), measured here against the locked comparator.

*Benchmark for time (§2.7):* not available; t₅ has not been scored.

*Manipulation checks (§2.8).* MC_Complete: 1,602 of 1,602 calls answered (1,603 attempt lines); every model × language × phase 100%. MC_Served: 0 mismatches in 1,602 answered calls (PASS). MC_Language, all answers: ES Claude Fable 5.2 0.6292, GPT-6 Astra 0.5056, Gemini 4 Argon 0.5112 — **flagged (below 95%)**; KO 0.9944, 1.0000, 1.0000; ZH 0.9551, 1.0000, 1.0000. Phase B only: every cell 1.0000 except ZH Claude Fable 5.2 0.9667 (87 of 90; none flagged). The ES flags come from the yes/no answers (Phase A in-language share 0.2500, 0.0000, 0.0114): the fixed rule counts an answer as Spanish only if Spanish function words outnumber English ones, and a short answer such as "Sí." contains none of the listed words. MC_Script: 0 Chinese answers with a Traditional-only character for every model (none flagged). MC_Alias: 110 matches of collision-prone aliases exported in 87 calls (KO 나스 → NARS 73, 로드 → Rhode 7, 재규어 → Jaguar 1; ZH 知更鸟 → Redbreast 12, 歌德 → Grado 11, 日产 → Nissan 4, 高斯 → Koss 2); counts only, no match was read for this entry. MC_Truncation: 0 calls at the output cap (finish reasons STOP / completed / end_turn only; none flagged). MC_Window: first call 2026-11-25 06:00:30.81 UTC, last call finished 14:39:03.01 UTC, 8.64 h (PASS). MC_Budget: $28.129352 from recorded usage ($28.1294), no call unsent, no pause or stop (Entry 8 records the strict figure).

*Sensitivities (§7.5), H_Lang_Presence, ρc (95% interval), p, verdict:* S-Language ES 0.9307 (0.8638–0.9588), KO 0.8672 (0.7636–0.9245) — no Phase B answer excluded, equal to the primary — ZH 0.8065 (0.6795–0.8817), 3 answers excluded (Claude Fable 5.2, v0.23 question EA-1, runs 1–3); S-Script ZH 0.8117 (0.6850–0.8852), no answer excluded, equal to the primary; S-Alias ES 0.9307 (0.8638–0.9588; no ES alias), KO 0.8635 (0.7589–0.9218; 1 coded cell differs from the primary), ZH 0.8126 (0.6862–0.8858; 4 cells differ). p = 0.0001 and the verdict CONFIRMED in every line, as in the primary test. S-Uncentred is the locked scorer's `rho_uncentred_comparability`.

*Descriptives (§2.9).*
1. rel1 / rel3 (t₄ English beside ES, KO, ZH): Claude Fable 5.2 0.9120 / 0.9688; ES 0.9381 / 0.9785, KO 0.8944 / 0.9621, ZH 0.8915 / 0.9610. GPT-6 Astra 0.9040 / 0.9658; ES 0.9220 / 0.9726, KO 0.8579 / 0.9477, ZH 0.8802 / 0.9566. Gemini 4 Argon 0.8798 / 0.9565; ES 0.9098 / 0.9680, KO 0.9063 / 0.9667, ZH 0.8906 / 0.9607.
2. Recognition, 88 yes/no questions (recognized of 88 coded; no non-answer): t₄ English Claude Fable 5.2 85, GPT-6 Astra 87, Gemini 4 Argon 87; ES 83, 87, 86; KO 81, 82, 85; ZH 83, 85, 86.
3. Answer form: the measured language factor (cost per answered call in L / English), category questions: ES 1.2273, KO 1.2371, ZH 1.2698 pooled (per model ES 1.2256 / 1.3125 / 0.9558, KO 1.2998 / 1.3076 / 0.8864, ZH 1.2388 / 1.3537 / 1.0605 for Claude Fable 5.2 / GPT-6 Astra / Gemini 4 Argon); yes/no questions: ES 1.1324, KO 1.5474, ZH 1.2310 pooled. §6.2's planning factors were ES 1.25, KO 1.75, ZH 1.50 (central). Characters per category answer (English → ES / KO / ZH): Claude Fable 5.2 1,922.5 → 2,112.6 / 1,129.8 / 945.9; GPT-6 Astra 2,990.0 → 3,156.8 / 1,516.8 / 1,320.5; Gemini 4 Argon 5,557.0 → 4,971.1 / 2,173.6 / 2,202.0. Registry brands named per category answer: Claude Fable 5.2 6.1778 → 7.8333 / 5.1444 / 5.8333; GPT-6 Astra 5.4667 → 6.1111 / 3.5111 / 4.3667; Gemini 4 Argon 6.6222 → 6.7444 / 4.6222 / 5.2111. Finish reasons: STOP, completed and end_turn only; 0 refusals. Token means per call are in the JSON.
4. Script of brand mentions (cells; Latin only / native only / both): KO 1,195 mentions, 161 / 188 / 846 (with a Latin form 0.8427, with a Hangul form 0.8653); ZH 1,387 mentions, 468 / 134 / 785 (with a Latin form 0.9034, with a Han form 0.6626). Per model in the JSON.
5. Home-language descriptive: **not computed.** §2.9 item 5 requires a country column "built from cited sources before the lock"; none was built (it is not among the manifest's files and no v0.62 file holds it). Building it now, after scoring, would not meet that condition.
6. Cost per model × language (recorded usage, US$): ES Claude Fable 5.2 3.021124, GPT-6 Astra 5.044550, Gemini 4 Argon 1.143116; KO 3.278124, 5.040670, 1.059770; ZH 3.071112, 5.208700, 1.262186; total 28.129352. Tokens per cell in the JSON.

**What changes:** the paper can report these items, marked as computed after the scoring run under this entry. **What does not change:** every verdict, the joint reading, `v62_verdicts.json`, the coded tables, the raw file and every locked file. Under the pre-registration's own rules none of these items bears on a verdict: §7.5's abstract rule covers S-Denon, S-Headphones and S-COI only, and S-Language, S-Script and S-Alias give the primary verdict in every language anyway; the §2.3 flag is not raised; MC_Language flags (ES, all answers) and MC_Alias change no code (§2.8).

**Dated note to Entry 7 (Wed 2026-11-25, about 8:15 pm CT = Thu 2026-11-26, 02:15 UTC; written by the runner; a completeness record, nothing recomputed).** The MC_Language paragraph above gives the Phase A (yes/no) shares for Spanish only. `data/v62_planned_items_v0_62.json` (`2.8_manipulation_checks.MC_Language.per_model_language`, key `zh|claude-fable-5-2|A`) also flags one Chinese cell: Claude Fable 5.2, yes/no answers, 83 of 88 in Chinese, share 0.9432, `flag_below_95pct` true. Its all-answers share (170 of 178, 0.9551) and its Phase B share (87 of 90, 0.9667) are not flagged, as stated above; every other KO and ZH cell is 1.0000 or unflagged. The paper (v0.62-paper, §3.10) already reports this flag ("also flags Chinese Claude Fable 5.2 (0.9432)"). Under §2.8 an MC_Language flag changes no code, so this note changes no verdict, coded table or locked file; the sentence "MC_Language flags (ES, all answers)" above should be read as "MC_Language flags (ES, all answers; ZH Claude Fable 5.2, yes/no answers)".


---

## Entry 8 — The one timed-out call: charged $0 by the guard, not the §6.5 worst case; and the re-run pass of that call (dated Wed 2026-11-25; written after the one scoring run, commit 262464d; a record, no change to the design)

**Type:** post-collection record. Approved by the pre-registrant Wed 11/25, 1:15 pm CT. Written by the runner. **No design, file, spend record or verdict changes:** `v62_raw.jsonl`, `v62_budget_state.json` and the collection logs keep their bytes. All figures below are read from those files and recomputed with `budget_v0_62` unchanged.

**(i) The charge.** In the main collection pass (Wed 2026-11-25, 00:00:30–03:22:57 CT), call `ko|v19|B|phase_b__q6_iconic|gemini-4-argon|S0|1` started 06:14:02 UTC (00:14:02 CT) and ended 28 s later with "ConnectTimeout: [Errno 60] Operation timed out" (raw line 155: status error, 1 attempt, no usage parts, cost $0). §6.5 rule 2 says that every attempt of a synchronous call that returned no usage (timeouts and other transient failures) is costed at the request's worst case (2,000 input and 16,384 output tokens). The guard charged $0. The reason, in the locked code: `call_google_current` turns only Google's server errors and HTTP 429 into a transient error; the connection timeout reached `_call_with_retry` as an ordinary error, so it was not retried (1 of 3 attempts) and was recorded as a final non-transient error, which `_unknown_attempts` counts as not billed. (A GPT-6 Astra call that started ten seconds later, `es|v23|B|CC-3|gpt-6-astra|S0|1`, also lost its first attempt; the OpenAI path classes that as transient, so it was retried, answered, and its failed attempt was charged at the worst case, $0.8392, as rule 2 requires; that charge is in the recorded spend.) Under strict rule 2 the timed-out Gemini 4 Argon attempt costs (2,000 × $2 + 16,384 × $10) / 10⁶ = **$0.16784** (November price; `budget_v0_62.worst_case`). The files hold no usage for that attempt.

| | Recorded (guard) | Strict §6.5 rule 2 |
|---|---|---|
| Main pass spend | $28.121898 | $28.289738 |
| Total spend after the re-run pass | $28.129352 (reported $28.1294) | **$28.297192** |
| Block-1 call spend × 3.0975 (projection check) | $9.532752 × 3.0975 = $29.53 | $9.700592 × 3.0975 = $30.05 |

No guard decision would have differed: while the call was in flight its reservation of two worst cases ($0.33568) was held; the projection stays below $80 either way, and the $80 pause and $100 stop were never near. The paper reports $28.1294 from recorded usage, with $28.2972 under strict rule 2 beside it.

**(ii) The re-run pass.** §5.3 keeps v0.42's retry policy and re-run pass. The re-run pass of this one call was a later `acquire_v0_62.py --collect --window 2026-11-25 2026-12-02 --deviation-entry 3` with `--approve-projection "Pablo, Wed 2026-11-25 7:15 am CT, control chat: ok to rerun"` from the pre-registrant (`data/collect_v0_62_rerun.log`): start 08:38:44 CT, prereg and window guards passed (deadline 2026-11-28 06:00:30 UTC), 1,601 of 1,602 calls already done, spend $28.1219; the call started 14:38:45.95 UTC and answered ok at 14:39:03.01 UTC (08:38:45–08:39:03 CT; served gemini-4-argon, finish reason STOP, 47 input and 736 output tokens, $0.007454); spend $28.1294; collector exit 0 at 08:39:04 CT. The approval is in `v62_budget_state.json` (recorded 14:38:45.89 UTC, spend at approval $28.1219). The failed attempt line is kept above the answered line (append-only; 1,603 lines, 1,602 calls). The pass ran inside the 72-hour span (last call 8.64 h after the first). Read against the locked `run_collection`, the projection pause applies only while calls of later blocks remain unsent; none did, so this pass would not have paused without the approval either. Acquisition was then locked (commit 37ac08b).

**What does not change:** the recorded spend in the raw file and budget state, the guard code, the coded tables, the scoring and every verdict.

---

## Entry 9 (after publication, 25 December 2026): the pages of one source

**What was wrong.** The paper gave Steenkamp and Baumgartner (1998), *Journal of Consumer Research*, 25(1), as pages 78 to 90. The article runs from 78 to 107 (Crossref record 10.1086/209528).

**What changes.** The pages in the reference list, and a line on the title page that points here. Nothing else in the paper.

**How it was found.** Another session of the same AI model that helps to write our papers checked every reference against public records, and a second one opened the sources again before this note. No person has checked it.

**Effect on the registered verdicts:** none.
