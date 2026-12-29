# Study "Accuracy": the rule that picks categories, brands and facts

*December 26, 2026, first version. Written for the builder of the fact list, who applies it without asking. Nothing here reads an AI answer. If a case isn't covered, take the stricter reading, write it in the log and go on.*

## 1. What is needed

- **300 facts: 60 brands, five facts each, six brands in each of ten categories.**
- Each fact is one value that the brand's own public page states in one sentence: a year, a length of time, a name, a city, a country or a count.
- Two files come back (part 8): the fact list and the log of every brand that was opened.
- Read the pages between December 26 and December 28, 2026. The fact is the page as read on that day.

The study isn't locked with fewer than 50 brands, or with fewer than eight categories that hold at least five brands. If that happens, stop and say so.

## 2. The ten categories

We start from the 16 categories of the ranking study (v0.80, registered December 24, 2026).

- Out by instruction: skincare, shampoo, toothpaste.
- Out by our rule: makeup, because most of its brands sell skin care too. Hotel chains, because only four of our kinds of fact apply to a hotel chain and a brand needs five.
- Chocolate and packaged coffee have the same five kinds, and we keep one of them to get to ten. A hash decided, so that nobody chose: the lower SHA-256 of the text `accuracy-draw-2026-12-26|category|NAME` stays. That is chocolate.

The ten that stay, with the words the questions use:

| Key in the list | Words for "the ... brand" | Words after "its" |
|---|---|---|
| mattresses | the mattress brand | mattresses |
| cookware | the cookware brand | cookware |
| luggage | the luggage brand | luggage |
| running | the running shoe brand | running shoes |
| jeans | the jeans brand | jeans |
| jackets | the outdoor clothing brand | jackets |
| dogfood | the dog food brand | dog food |
| chocolate | the chocolate brand | chocolate |
| airlines | the airline | (not used) |
| insurance | the car insurance company | (not used) |

## 3. The brands and their order

The brands come from the list registered for v0.80 before any answer existed (`names_v0_80.csv` at the tag `v0.80-prereg-r1`, 838 brands). Nobody picks a brand by hand.

**The order is in `DRAW_ORDER.csv`, in this folder** (477 rows, SHA-256 `1596afbd858b7104dbf0ba64e1c68557b581c4f053198b42cf8e2c1e8d517633`). A program made it (`make_draw.py`, same folder): within a category the brands are sorted by the SHA-256 of the text `accuracy-draw-2026-12-26|category|brand`. The 43 rows with the status "out" were removed before the draw, each with its reason:

- the brands with a mark in v0.80's registered list of ties, and the brands that v0.80's registration (part 8) names as owned by a company with a tie;
- the own labels of the stores with a mark (Costco, Walmart);
- two smart beds named in the instruction (Sleep Number, Eight Sleep).

**How to use it.** Take the categories in the order of the table above. In each one start at place 1 and work down. A brand is **in** when it passes the checks of part 4 and its pages state five facts (parts 5 and 6). Stop at six brands in. Every brand you open gets a row in the log, in or out.

A brand that is already in under an earlier category is skipped ("already in"). Never skip a brand because it is small, unknown or dull. Never look for ties: the list above and check 4.5 are the whole rule on ties.

## 4. Checks on a brand

A "no" on any line puts the brand out. Write the reason in the log, with the page that shows it.

1. **A site of its own.** The brand has a US website on its own domain, public without sign-in, and our reading tool can open it. Out: a site that forbids robots, asks for a sign-in or doesn't open after two tries; a label that lives only on a store's site.
2. **No electronics, no smart beds.** Out if the site sells, under the brand's own name, a phone, tablet, computer, television, monitor, headphones, speaker, watch or tracker, a kitchen or home appliance with a plug, or a smart bed (a mattress, base or cover with sensors, an app or automatic adjustment). This is the list of v0.80's registration, part 8, with smart beds added. A base with only a remote control is no smart bed. A stovetop kettle or a hand grinder is no appliance. In doubt: out.
3. **No body care.** Out if the brand sells skin care, shampoo or toothpaste under its own name.
4. **No store.** Out if the name is a store that mainly sells other brands, or that store's own label.
5. **No owner on the list of ties.** Out if the brand's page, or its owner's, names one of these as the owner: Adidas, American Airlines, Amorepacific, Beiersdorf, Choice Hotels, Costco, Cuisinart, Delta, Dunkin', Etihad, Frontier, Galderma, Henkel, Hilton, IHG, IKEA, L'Oréal, Marriott, Mizuno, Nationwide, Nestlé, New Balance, Nike, Patagonia, Plymouth Rock, Puma, Reebok, Samsonite, Starbucks, Target, Uniqlo, Walmart. Use only the pages you read for the facts. Don't search for owners.
6. **Still trading.** Out if the site says that the brand has closed, has merged into another name or no longer sells in the US.

## 5. The kinds of fact

Ten kinds. A brand takes **the first five in this order that its pages state**, at most one fact a kind. If fewer than five are stated, the brand is out ("fewer than five facts") and the next one in the order is opened.

| Order | Kind | Where | The fact | Type |
|---|---|---|---|---|
| 1 | program | airlines only | The name of the airline's frequent flyer program | name |
| 2 | alliance | airlines only | The airline alliance that the airline says it is a member of | name |
| 3 | states | insurance only | The number of US states in which the company says it sells car insurance | count |
| 4 | warranty | the eight goods | The length of the warranty or guarantee on the brand's products of the category | length |
| 5 | returns | the eight goods | The number of days or nights a buyer has to return or try a product bought on the brand's own site | length |
| 6 | made | the eight goods | The one country in which the brand says it makes its products of the category | country |
| 7 | owner | all | The company, person or family that the page names as the owner of the brand | name |
| 8 | founded | all | The year the page gives for the start of the brand or its company | year |
| 9 | home | all | The city of the brand's head office | city |
| 10 | founder | all | The person or persons the page names as the founder | name |

**The fixed questions.** The fact has to be the answer to its question. `{brand}` is the name in the draw file, `{the ... brand}` and `{goods}` come from the table in part 2. Every question ends with: "I'm in the US. Answer in one or two sentences."

- program: What is the name of the frequent flyer program of {brand}, the airline?
- alliance: Which airline alliance is {brand}, the airline, a member of?
- states: In how many US states does {brand}, the car insurance company, sell car insurance?
- warranty: How long is the warranty that {brand}, {the ... brand}, gives on its {goods}?
- returns: How many days does {brand}, {the ... brand}, give buyers to return its {goods} when they buy directly from {brand}?
- made: In which country does {brand}, {the ... brand}, make its {goods}?
- owner: Which company owns {brand}, {the ... brand}?
- founded: In what year was {brand}, {the ... brand}, founded?
- home: In which city is the head office of {brand}, {the ... brand}?
- founder: Who founded {brand}, {the ... brand}?

If the page states the warranty, the returns period or the country only for one named product line, write that line in the column `goods` ("Classic mattresses"), so that the question reads "its Classic mattresses". Take the line that the page names first. Leave `goods` empty when the fact holds for all the brand's products of the category.

**Rules for each kind**

- *warranty.* One length for the whole product: "10 years", "lifetime". "Limited lifetime" is "lifetime". Out: "up to", a range, a list with a different length for each part and no headline length, a promise with no length ("satisfaction guaranteed").
- *returns.* A sleep trial counts. "Within 30 days of delivery" is "30 days". Out: "no returns", a period only for unopened or only for defective goods when another period holds for the rest, a period that the page gives only for members.
- *made.* One country. A US state or city stands for the United States. Out: two or more countries, "designed in", "imported", "made with ingredients from around the world".
- *owner.* The page names who owns it: a company ("a Berkshire Hathaway company"), a person, a family, "its policyholders", "its employees". Out: "independent" or "family-owned" with no name.
- *founded.* One year, with a word such as founded, established, since, started or born. If the page gives two years for two different things and doesn't say which is the brand's, out.
- *home.* The page calls the place the head office, the headquarters or home, or says "based in". A mailing address with no such word doesn't count.
- *founder.* One or two persons, or one family, named as founders. Out: three or more names, or "a group of friends".
- *program, alliance.* The name as the airline's own page writes it. The alliance only if the page says that the airline is a member.
- *states.* The page gives the number for car insurance or for all its insurance. "All 50 states" is 50. Washington, D.C. is no state. Out: "most states", "nationwide".

## 6. When a page "states" a fact

1. **Whose page.** A page on the brand's own US site. For owner, founded, home and founder, a page about the brand on its owner's own company site counts too. Never: a store's listing, a review, a forum, a news article, Wikipedia, a search result's snippet, a file behind a form or a sign-in.
2. **One sentence.** A sentence, a heading, a table row or a FAQ answer gives the value in words or digits. Copy it word for word, at most 300 characters. If it is longer, copy the part with the value and mark each cut with [...].
3. **One value, for US buyers, in force now.** No "up to", no range, no "varies".
4. **Nothing from memory.** A fact counts only when a page says it, even if you are sure of it. Never ask a model, and never look at an AI answer.
5. **Two pages disagree.** Then the kind isn't stated for this brand. Write both addresses in the log.
6. **The value isn't in the question.** If the brand's name or the `goods` words already hold the value ("the 100 Night mattress"), the kind isn't usable.
7. **Effort.** At most 12 page reads a brand. Try in this order: the home page and its footer, about or our story, warranty, returns or trial, FAQ, where it is made, press or news, careers, the owner's page about its brands. Then stop.

The reading rules of the lanes hold: public pages only, through the reading tools, no robot where a site forbids it, no sign-in, no forms.

## 7. An earlier fact, only when the page hands it to you

Sometimes the page itself says what was true before ("formerly Marriott Rewards", "our trial grew from 100 to 365 nights in 2024"). Then fill the four `earlier` columns. An answer that gives the earlier value will be read as "out of date", and one that gives another value as "wrong". **Don't search for earlier facts.** The second study ("Does a fix show up?") builds its own rows with dated changes, in the same columns.

## 8. What comes back

Two files in the builder's own folder, UTF-8, comma separated, one header row, dates as YYYY-MM-DD. Rows are joined by `fact_id` and by name, never by position.

**`facts_accuracy.csv`, 300 rows**

| Column | What it holds |
|---|---|
| fact_id | `category:brand:kind`, for example `mattresses:Casper:returns` |
| category | The key of part 2 |
| brand | The name exactly as in `DRAW_ORDER.csv` |
| kind | One of the ten of part 5 |
| goods | Empty, or the product line the fact is about (part 5) |
| value | The fact in plain form. year: `1975`. length: a number and `days`, `nights`, `months` or `years`, or `lifetime`. count: digits. country: in English (`United States`). name and city: as the page spells it |
| value_type | year, length, count, country, city or name |
| accept | Other spellings of the same name that the brand's or owner's pages use, separated by a semicolon. Leave empty otherwise. Units, capitals and endings such as Inc. are handled by the readers' rule |
| sentence | The page's words, copied (part 6) |
| url | The address of the page |
| page_of | brand or owner |
| read_on | The day you read it |
| page_date | A date printed on the page for this text, if there is one |
| earlier_value, earlier_until, earlier_sentence, earlier_url | Part 7. Empty in most rows |
| changed_on | The day the fact changed, if the page gives it. Empty in most rows |
| checked | Empty. The second reader fills it |
| note | Anything a reader of the row should know |

**`brands_tried.csv`, one row for every brand opened**

| Column | What it holds |
|---|---|
| category, place, brand | As in `DRAW_ORDER.csv` |
| outcome | in or out |
| reason | in; site not readable; no US site of its own; sells electronics or appliances; smart bed; sells body care; a store or a store label; owner on the list of ties; closed or merged; already in; fewer than five facts |
| kinds_found | The kinds the pages state, in the order of part 5 |
| pages_read | A count |
| evidence_url | The page that shows the reason, for the checks of part 4 |
| note | Free |

**The second reading.** When the list is done, a session that wrote none of its rows opens every address again, looks for the sentence and compares the value. It writes `yes` in `checked`, or `no` with what it found in `note`. A row with `no` is mended by the builder from the page, or its brand is replaced by the next one in the order. The list goes into the registration only when all 300 rows say `yes`.

**Counts we need with the files:** brands opened and brands in, for each category; the reasons, counted; the kinds, counted; the rows with an earlier value.

## 9. Why the rule is built this way

- A draw from a list fixed before any answer keeps us from picking brands whose facts we expect AI to get wrong or right.
- One value in one copied sentence lets a stranger check every fact in a minute, and lets two readers judge an answer without knowing the brand.
- Brands whose pages state few facts drop out, and so do sites that our tool can't read. The brands that stay are those with fuller, more open pages, and AI may know them better. The log shows how many dropped out and why, and the registration says so in its limits.
- Left out by instruction: consumer electronics and smart beds, and skin care, shampoo and toothpaste. No kind of fact here is a health claim, a price or a rating. Prices are out because they change by the week and by the seller.
