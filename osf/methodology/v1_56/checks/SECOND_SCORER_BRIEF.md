# Brief for the second scoring program of "Accuracy" (v1.56)

You write one program, `checks/second_scorer_v1_56.py`, from the registration's text alone. Its use is to show whether that text can be read in only one way, and whether the first program does what the text says. So a difference is a finding. Don't smooth it over.

## What you may open

- `prereg/PRE_REGISTRATION_v1_56.md`, §2.3, §3 and §4. The rest of that file if you need it.
- This page, and `checks/made_up_cases_v1_56.py`, which writes made-up files to try your program on.

## What you may not open before your checksum is committed

Anything in `scripts/`, `checks/compare_scorers_v1_56.py`, anything in `design/`, `DEVIATIONS.md`, and any earlier version or review of this study. If you have seen one of them, say so and stop: another session has to write the program. Never open an answer or a result of the study itself.

## The order

1. Write the program. Import nothing from `scripts/`. Python 3 with numpy and scipy is enough.
2. Try it on the made-up cases: `made_up_cases_v1_56.py FOLDER`. You will see whether it runs. You won't see what the first program says.
3. Write down in `checks/SECOND_SCORER_NOTES.md` every place where the text could be read in two ways, and which way you took. An empty list is an answer too.
4. Commit both files. Write the SHA-256 of the program into the commit message.
5. Only now run `compare_scorers_v1_56.py --cases`. It runs both programs on every case and compares each label and figure to nine decimals.
6. If it says DIFFERENT, change nothing yet. Report the lines. The control chat decides whether the text, the first program or yours is wrong. The text is mended first, before the lock, and the log says so.

## How your program is called

`second_scorer_v1_56.py CODED FACTS OUT`

- `CODED`: a table (CSV, UTF-8, first line with the names). One row an answer.
- `FACTS`: a whole number, how many facts were asked.
- `OUT`: the file your program writes, JSON.

The columns of `CODED`:

| Column | What it holds |
|---|---|
| `answer_id` | A name for the row. Nothing depends on it |
| `fact_id`, `category`, `brand`, `kind` | Of the fact that the answer is about |
| `owner_group` | The company. The unit of every range |
| `model` | One of `claude-fable-5-2`, `gpt-6-astra`, `gemini-4-carbon`, or `planted` |
| `round` | 1 or 2, and 0 for a planted answer |
| `planted` | Empty for a real answer. For a planted one its known verdict: `right`, `wrong` or `not stated` |
| `planted_form` | The form of hedge of a planted answer, 1 to 8, or 0 for a plain sentence. Empty for a real answer |
| `reader_1`, `reader_2` | The reader's verdict: `right`, `wrong` or `not stated`. Anything else, also `Wrong` or a word with a space behind it, and an empty cell mean that this reader gave none |

The rows can come in any order, and the result may not depend on it.

For your information only: where a fact names two founders or owners, the readers call an answer right that names one of them, unless it says that this one was the only one. That is settled in the readers' verdicts before your program sees them. Your program does nothing about it.

**Refusals.** Your program ends with an error code and a message with the word STOP, and writes nothing, in the eight cases of the registration's §3, "When nothing is scored". In terms of the table:

1. Two rows with an empty `planted` have the same `fact_id`, `model` and `round`.
2. Two rows with a filled `planted` have the same `fact_id` and `planted`.
3. A filled `planted` is none of `right`, `wrong`, `not stated`.
4. In a row with an empty `planted`, `model` is none of the three names.
5. In a row with an empty `planted`, `round` isn't `1` or `2`.
6. In any row, `owner_group` is empty or only spaces.
7. The file holds more different `fact_id`, over all its rows, than `FACTS`.
8. A `fact_id` of any row has no row with `planted` = `wrong`, or none with `planted` = `right`. Or the file holds fewer different `fact_id` than `FACTS`.

The `model` and `round` of a row with a filled `planted` aren't looked at. A planted row with an empty reader cell is a row on file: it is no refusal. With no rows and 0 facts it doesn't stop: the word is NOT ENOUGH ANSWERS and every share by model and round is 0.

## What it writes

Numbers in full, not rounded. A value that can't be worked out is `null`. A figure whose range can't be worked out keeps its `value` and its `groups`. Every key has to be there. An object called *range* below has the keys `value`, `lo`, `hi` and `groups` (how many companies are among its answers). A *share* has these four and `hits` and `n`. With no answers at all, `value`, `lo` and `hi` are `null` and the counts are 0.

| Key | What it is |
|---|---|
| `bars` | `{"caught_above": 0.8, "false_flags_below": 0.05}` |
| `n_facts` | `FACTS` |
| `answers_expected` | Facts times models times rounds |
| `answers_on_file` | Real answers in the file |
| `answers_judged_by_both` | Real answers that are judged |
| `judged_share_by_model_and_round` | Keys `MODEL\|ROUND`, such as `gpt-6-astra\|2`: judged real answers divided by the facts |
| `judged_share_of_planted` | Keys `wrong`, `right`: judged planted answers of that kind divided by the facts |
| `owner_groups` | Companies with a judged real answer |
| `floor_met` | true or false |
| `H1_flags_hold` | `label` (CONFIRMED, FALSIFIED or UNDETERMINED), `caught` (share), `false_flags` (share). The two shares are given below the floor too |
| `planted` | `by_reader`: for `reader_1` and `reader_2`, for each of the three known verdicts, `n` (planted answers of that kind on file) and `as_planted` (how many this reader read so). `flagged_by_form`: for `wrong` and `right`, for each form that occurs, as text, `n` (all on file, judged or not) and `flagged` |
| `agreement` | Over the judged real answers: `n`, `same_verdict` (share), `alpha` (range), `ac1` (range) |
| `fact_check` | READY, NOT READY, NOT SHOWN READY or NOT ENOUGH ANSWERS |
| `shares` | `null` unless the word is READY. Then the object below |

**`shares`:**

| Key | What it is |
|---|---|
| `n` | The judged real answers |
| `all` | Keys `right`, `wrong`, `not stated`, `readers differ`: a share each |
| `wrong_by_at_least_one_reader` | A share |
| `by_model`, `by_kind`, `by_category`, `by_round` | For each value that occurs among the judged real answers, as text: `n`, how many they are, and `right`, `wrong`, `not stated`, `readers differ`, each a plain number from 0 to 1, the part of these n answers, without a range |
| `said_wrong_by_reader_and_model` | For each of the three models, for `reader_1` and `reader_2`: the part of that model's judged answers that this reader called wrong, whatever the other one said |
| `flags_right_at_least_of_100` | The whole number of §4, point 3 |
| `flags_come_back` | The share of §4, point 4 |
