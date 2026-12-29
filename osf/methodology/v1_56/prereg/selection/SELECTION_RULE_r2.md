# Study "Accuracy": the rule that picks categories, brands and facts, second version (r2)

*December 26, 2026. It replaces the first version (`SELECTION_RULE.md`, kept beside it). Read the first version for anything this file doesn't change: parts 3, 4, 6, 7 and the columns of part 8 hold as written, with the changes below.*

**Why it changed, and when.** The first version asked for five facts a brand. A trial of page reading on mattresses, the first category, showed what that costs: 26 brands opened, 4 in, about 75 page reads. A shop's site states its warranty and its trial, and seldom its owner, founding year, head office or founder. The rule was changed after that trial of page reading and before any AI was asked anything for this study. No answer existed, so the change can't lean on one. The registration says this in its own text.

## 1. What is needed now

- **About 150 facts: 56 brands, eight in each of seven categories, two or three facts a brand.**
- A brand is **in with two facts**. It gets a third if the pages already opened state one. Never more than three.
- At most **five page reads a brand**. Stop reading as soon as three facts are found.
- The study isn't locked with fewer than 40 companies (brands of one company count once), fewer than 100 facts, or fewer than five categories that hold at least five brands.

## 2. Seven categories

mattresses, cookware, luggage, running, jeans, jackets, airlines, in this order.

Dog food, chocolate and car insurance leave the study. They have no warranty and seldom a returns period, so a brand there would need the company facts that the trial showed to be scarce. `DRAW_ORDER.csv` isn't changed: its rows for the three are simply not used, and the order inside the seven is the same as before.

## 3. The kinds, in the order in which a brand takes them

1. program (airlines only)
2. alliance (airlines only)
3. warranty
4. returns (a sleep trial counts)
5. made
6. owner
7. founded
8. home
9. founder

A brand takes the first three of this order that its pages state, at most one fact a kind. The kind "states" is gone with car insurance. The questions and the rules for each kind are those of the first version, part 5.

So a goods brand will mostly carry warranty and returns, and a third fact where one turns up. An airline will mostly carry program and alliance.

## 4. Where a fact may come from

- warranty, returns, made, program, alliance: the brand's own US site only.
- owner, founded, home, founder: the brand's own site, **or** the owning company's own site, **or** a report that the company itself files with a regulator (for US companies the annual report on sec.gov). All three are the company speaking about itself. Write `brand`, `owner` or `filing` in `page_of`. A filing is read only if the reading tool is allowed there, and it counts toward the five page reads.
- Still never: a store's listing, a review, a news article, Wikipedia, a search result's snippet.

## 5. The readings of the builder's trial are now part of the rule

1. made: "handcrafted in", "made in" and "manufactures in" count. "Designed in", "assembled in" and "designed and assembled in" don't.
2. owner: counts when the page puts the brand inside a named firm or names a person as owner. A bare copyright line, "by X" and "made by X" don't.
3. When the text a visitor sees gives one number and the page's hidden description another, the kind isn't stated.
4. warranty: "Forever Warranty" is lifetime. A list by part and "up to" are out.
5. founded: a year with since, originated, launched or established counts, also when it is the year of the company behind the brand.
6. founder: a heading "Our Founder" over a name counts. If two pages name different founders, take the page that names both, and say so in `note`.
7. smart bed: a product called "Smart Bed" or "Smart Base" puts the brand out. A power base with a remote doesn't. In doubt, out.
8. The sentence may be as short as the reading tool allows (about 125 characters), with cuts marked [...].
9. If the tool serves a stored copy of a page, write the copy's day in `page_date` and "stored copy" in `note`. The fact is then the page as that copy shows it.

## 6. Work already done

The brands opened under the first version aren't opened again. Each is judged by this version from the log: a brand with two or more stated kinds is in, in draw order, until the category has eight. A brand that was in with five facts keeps the first three of the order above.

*(Added on December 26, 2026, before the lock.)* Part 7 of the first version says that an answer with an earlier value will be read as "out of date". That verdict no longer exists: such an answer counts as wrong.

## 7. What comes back

The same two files and columns as before. `facts_accuracy.csv` now has about 150 rows, and a brand has two or three. The second reading of every row stays. *(Added on December 26, 2026, before the lock: a fact that it doesn't mark AGREE leaves the list, and so does a brand left with one fact, if no replacement was read in time.)*

## 8. What the smaller list costs

The table is in part 6 of the registration ("The size of the list"), written by program from the made-up worlds of both sizes. The number of brands stays near 60 and brands are what the ranges rest on, so the smaller list widens the ranges and doesn't change what the main test can say. With two or three facts a brand, nothing can be said about one brand or one kind of fact, and tables by kind are thin. *(This part was shortened on December 26, 2026, before the lock, when the main test changed. The rule itself is untouched.)*

## 9. What the selection does to the claim

- Every fact is one that a brand states plainly on a page our tool could read. Brands with thin, closed or contradictory pages drop out. So the study speaks about facts that are easy to find on the brand's own site. For facts that are hard to find, AI may do worse, and this study can't tell.
- Most facts are now warranties and returns periods of goods sold online. The share of wrong answers describes those kinds, in seven categories. It isn't a figure for "brand facts" in general, and company facts such as owner or head office are too few here to be read apart. *(Added on December 26, 2026, before the lock: founding years came out as frequent as warranties. The counts are in part 2.1 of the registration.)*
- The log counts every brand opened, every brand dropped and why, so a reader can see how strong the filter was.
