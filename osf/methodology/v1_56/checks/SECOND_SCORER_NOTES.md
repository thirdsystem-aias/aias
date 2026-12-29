# Notes on the second scoring program (v1.56)

The program rests on `PRE_REGISTRATION_v1_56.md` and `SECOND_SCORER_BRIEF.md` alone. The first program and its tests were never opened. We read the whole registration, §6 included.

**Twice written, twice compared.** The first version was finished, and its SHA-256 committed, before any comparison (9571d20e6a063a6ae102add18abe4f07ddec7009d4e32e2ec9e30e57d9e83608). It then agreed with the first program on every made-up case. Its notes listed 11 places where the text could be read in two ways. The registration and the brief were made exact on them, and eight cases became refusals. This second version adds these refusals, from the new text. Nothing else in the program's work changed. We had by then read `made_up_cases_v1_56.py` and `compare_scorers_v1_56.py` as they stood for the first comparison.

| Place | What the text says now | What the program did before |
|---|---|---|
| One range missing, the other alone would say FALSIFIED | UNDETERMINED | The same |
| Alpha or AC1 has no value without some company | No range; the figure and `groups` stay | The same |
| Tables by model, kind, category, round | Shares from 0 to 1, without a range | The same |
| A value that occurs only in unjudged answers | No row | The same |
| `n` in `flagged_by_form` | All on file | The same |
| `said_wrong_by_reader_and_model` | The three models of the panel | The same |
| A fact without its planted wrong or right row | STOP | Counted what was on file |
| Another model, another round, no company, more facts than asked | STOP | Counted them |
| `Wrong`, or a word with a space behind it | No verdict | The same |

**Still open, and how the program reads it:**

1. §4, point 3: with an end missing the figure is `null`. This can't happen after a READY.
2. A missing column, or FACTS that is no whole number: STOP. The text doesn't name these cases.
3. Names are compared letter by letter. `Acme` and `Acme ` are two companies, and an empty `fact_id` is a fact like any other.
4. A fact with two different companies, categories or kinds in its rows is no refusal. Each row counts under its own.
