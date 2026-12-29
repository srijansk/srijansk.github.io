# Data for "Ask Your Agent What It Couldn't Find"

Everything behind the numbers in [the article](https://srijansaket.com/writing/ask-your-agent-what-it-couldnt-find/).

| File | What it holds |
|---|---|
| `plans.md` | The four plans, each written before its run, with what would count against the idea. One addition to the last plan is marked as added later |
| `prompts.md` | Every instruction the agents got, word for word |
| `note-ratings.csv` | All 494 usable questions with the asker's note, and how the two raters sorted each one: `FINDABLE` if the data or its documentation could tell you what the note says, `UNWRITTEN` if not |
| `questions.json` | The 156 questions that were tested, with the note, the exact tables and columns, and the reference query |
| `first-test.csv` | 1,248 answers: 156 questions, 2 models, 4 kinds of help |
| `first-test-checks.csv` | For the 312 question-only answers: whether the agent's line names the gap (two raters), the plain summary and what two simulated askers said to it, and the second agent's list |
| `start-to-finish.csv` | 312 first answers with what the agent did and left open, the reply, and the revised query |
| `third-test.csv` | 312 rows, one per question and model: the reworded question, the queries from the three ways of working, and whether each was right |
| `third-test-costs.csv` | Tokens, tool uses, time and database queries for each of the 88 runs behind the cost figures |
| `kinds-of-context.csv` | The 36 questions that drew a correction, what was said, and the kind each of the two models put it in |
| `score.py` | The marking script. `strict` is the one behind the numbers in the text, unless the text says otherwise |

## To check a number

Get the databases from [BIRD Mini-Dev](https://github.com/bird-bench/mini_dev), run a query from either CSV and the matching `reference_sql`, and compare them with `strict` in `score.py`.

A share of the whole benchmark is `(39 x share on the 39 + 455 x share on the 117) / 494`.

## Good to know

- The models were Claude Sonnet 5.6 and Claude Opus 5.6, run between 26 and 29 December 2026. Each question was run once per model and kind of help, one agent per database, so answers from one agent are not fully independent.
- 494 of the 498 questions could be used. Two have no note, and two have reference queries that take over ten seconds.
- The two models that sorted the notes agreed with a kappa of 0.68, where 1 is full agreement. A question went into the 39 if either model said the data could not settle it.
- Two runs that shared a scratch file were discarded and repeated before scoring. The plan had not foreseen that.
- The pass marks for the start-to-finish run were at least half of the gain from a full note, and under 3% of right answers turned wrong. They were set before the run, but after a replay of the first test had suggested it would pass.
- `strict` wants the same rows, exactly. Three answers in `start-to-finish.csv` miss only in the last decimal place: question 77 (Opus, first and final) and question 598 (both models, final). They are marked wrong here. Counting them as right, the replies cut wrong answers by 53% for Sonnet and 66% for Opus.
- In `start-to-finish.csv`, an empty `revised_sql` means there was no reply, so the first answer stands. `reply_prompted_by` is the simulated asker's own account: `did` and `both` are the 61 replies that corrected a misreading, `open` the 101 that did not.
- On five questions the asker's note looks wrong to the author, and the agent's first reading sounder. This is one person's view, and only the answers that a reply had fixed were checked for it.
  - 11: the note adds enrolment for grades K-12 to enrolment for ages 5 to 17, which mostly counts the same students twice.
  - 672: the note counts a location only if it spells out "United Kingdom", so "London, UK" is left out.
  - 1169: the note calls low uric acid abnormal, the reverse of medical convention. The documentation has the same sign.
  - 1247: every stored fibrinogen value is between 24 and 107, so by the note's range of 150 to 450 every reading is abnormal. The units probably differ.
  - 1256: the note counts a single "+" as abnormal C-reactive protein and leaves out the stronger grades and the high numbers.
- Taking the first reading as right on those five turns seven fixes into damage (11, 1247 and 1256 for Opus, 672 and 1169 for both) and makes Sonnet's first answers to 11 and 1256 right. That is where 30% and 14% in the article come from.
- The five kinds of context were set before the two models sorted the corrections, and there was no "none of these". They agreed on 31 of 36. Weighted to the whole benchmark, "who or what counts" still comes first (38%), and "where the line is" moves up to second (22%). Five of the 31 rest on corrections the author calls wrong or doubtful: 11, 672, 791, 1169 and 1247.
- Question 791 is the superhero question, where the note is wrong and the reference answer is right.
- The two trials on an invented company are not in this folder. When only a person could say which version was right, naming it settled the question. Naming a wrong one misled all four agents, though three said that something looked off.

## Longer notes on the numbers

**First test.** "A quarter" and "three quarters" are net changes: Sonnet's wrong answers on the 39 went from 25 to 19 with the pointer and 6 with the note, Opus's from 22 to 16 and 5. On the 117, the two models together went from 22 wrong to 16 and 7. The correctors had rewritten nine of the 39 notes. On the other 30 the note still did better, by 25 right answers to 16 for Sonnet and 26 to 18 for Opus. On the strongest-player question the column notes do drop a hint: a higher overall rating means "stronger overall strength". Opus used it.

**Second test.** The gains, 7.0 and 6.8 points, are 83% and 77% of what a note on every question gained. The asker sent 162 replies: 61 corrected a misreading and 101 did not. Of the 58 answers that were wrong in the first test and wrong again before any reply, the replies fixed 37.

**Follow-up checks.** Two fell short of the bar set in the plan. The special-role reviewer had to beat a second agent doing the same job, and didn't (11 of 22 against 14). That second agent was the other model, so the check changed the model as well as the role. A plain summary written by another agent had to expose half of the 23 wrong answers whose gap the first agent hadn't named. It exposed 10, and drew objections to 6% of right answers.

**Third test.** The questions were reworded with any ambiguous word left alone, so a saved correction was easy to match to its question. Each database had its own file of corrections (two were empty), with the old question beside each one, and the agents were told in one line what it was. The files pooled both models' corrections, 61 in all, on 36 questions; `kinds-of-context.csv` has every one. Counting only the ones a model's own answers had drawn, 28 of 34 (Sonnet) and 24 of 27 (Opus) came back right, against 25 and 22 after a live reply. On the 120 questions without a correction, Sonnet gained two and lost two, and Opus didn't change. Saved corrections cut wrong answers by 57% for Sonnet and 74% for Opus against just asking. Without the five doubtful questions it is 51% and 68%. Counting every answer that follows a doubtful note as wrong, and every other answer to those five as right, it is 30% and 39%. The low ends of both 95% intervals (about 1 and 2.5 points) are below the bar (3.5 and 3.4), so the bar was cleared by the measured gains and not beyond doubt.

**Costs.** Tokens are what the tool that runs the agents reports at the end of a run. Two empty runs, one per model, used about 54,760, so that much is taken off. They count each piece of text once, while a bill also counts what is read again at every step. Asking for the summary took 1.3 and 1.4 times the tokens of just asking, and didn't make first answers better: 13.5 and 11.5 wrong per 100, against 12.5 and 10.0. The second test's revising step was run again to count its tokens. It gave the same mark on all 162 replies. The first round took 2.5 (Sonnet) and 1.9 (Opus) times as long as just asking, and the next time 0.8 times as long for both. Times depend on how busy the machine was.

**Your minutes.** An estimate, not a measurement. Reading: the words in `what_it_did` and `still_open`, weighted to the benchmark, at 238 a minute. Typing: the words of the corrections, at 40 a minute. That gives 22 minutes per 100 questions for Sonnet and 33 for Opus, and 4 to 6 minutes for each wrong answer avoided against just asking. At a full minute per answer, it is 17 to 19.

## Licence

The questions, notes and reference queries come from BIRD Mini-Dev, as corrected in [Arcwise-Plat](https://huggingface.co/datasets/uiuc-kang-lab/arcwise-plat), under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The other files here are shared under the same licence.
