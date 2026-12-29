# The plans, as written before each run

Words in square brackets replace a name or an internal reference. Figure numbers and quotes from the article refer to earlier drafts of it. The first digits of file names refer to working files. Nothing else was changed.

## 1. First test

Test plan (written 26 Dec 2026, before any test run)

**Question.** When someone hands an agent a data question, which kind of help changes the answer:
telling it *where* to look, or telling it *what the asker means*?

**Benchmark.** BIRD Mini-Dev (11 real SQLite databases) in the Arcwise-Plat version, whose questions, notes
and answers were corrected by researchers at UIUC (Jin et al., arXiv 2601.08778). CC BY-SA 4.0.
494 of 498 questions are usable (2 have no note, 2 have reference answers that take over 10 s).

**Sorting, done blind to results.** Two raters (Claude Sonnet and Claude Opus, separately, same guide in
`02_rating_guide.md`) marked each human note FINDABLE or UNWRITTEN. Cohen's kappa 0.68.
UNWRITTEN = marked so by at least one rater (39). Stricter check = both raters (21).

**Sample.** All 39 UNWRITTEN questions plus 117 FINDABLE ones drawn at random, spread over the databases. 156 total.

**Four conditions, same questions in the same order.** Every agent has the database and its column documentation.
- A: question only
- B: + where (the exact tables and columns used by the reference answer; the strongest pointer possible)
- C: + meaning (the benchmark's own human-written note)
- D: + both

**Runs.** One agent per database and condition, answering all of that database's sampled questions.
Claude Sonnet first (44 agents), then the same with Claude Opus as a check on whether a stronger model changes the picture.
The Opus runs happen whatever Sonnet shows. No condition is re-run because of its score; a crashed agent is re-run once.

**Scoring.** Strict = BIRD's execution accuracy (same set of rows). Check = lenient match (column order, extra columns, rounding).

**Primary comparison.** Sonnet, strict, UNWRITTEN questions: accuracy with C against accuracy with B (exact McNemar).
**Also reported.** Every condition by group; note added on top of the pointer (D-B) and pointer on top of the note (D-C);
whether the note's gain differs between groups (label permutation); results weighted back to the full benchmark
(39 : 455); bootstrap intervals over questions, and over databases as a check; queries per question; and how often
an agent flagged that something was open, and its confidence when right and wrong.

**What would count against "meaning matters more than location".**
1. On UNWRITTEN questions the pointer helps as much as the note, or more.
2. The note helps FINDABLE questions as much as UNWRITTEN ones, so our sorting explains nothing.
Either one gets reported in the article.

**Known limits, stated up front.** The note was written by people who knew the reference answer, as the asker would.
The pointer comes from the reference answer too, and a column name can give away meaning, which favours B.
Notes also name columns, so C contains some location. BIRD has been public since 2023, so models may have seen it.
Questions in one batch share an agent and so are not fully independent. Both raters are models.

## 2. Follow-up checks

Follow-up plan (written 26 Dec 2026, 23:41 UTC, before any follow-up run)

**Why.** [The author] asked: what if the agent misses something and so never asks about it? And does it matter
whether one agent does everything or several agents take different roles?

**Cases.** The 312 question-only answers already collected (156 questions, Sonnet and Opus); 69 are wrong.
On the 39 UNWRITTEN questions the agent failed to name the right gap 22 times (Sonnet 8, Opus 14), and 11 of
those 22 answers were wrong. Those are the gaps nobody would have been asked about.

**Check 1: read-back.** A separate Claude (Sonnet) sees only the question and the analyst's SQL, and writes one or two plain
sentences saying what the SQL actually did. A simulated asker sees the question, the benchmark's note as "what you had in mind",
and the read-back, and answers OK, FIX or UNSURE. Two askers (Sonnet, Opus) work separately. Nobody is told
whether the answer was right, which model wrote it, or what it flagged. Caught = both askers say FIX.

**Check 2: a second agent in a different role.** A fresh agent of the same model gets the question, the analyst's SQL and
result, the documentation and the database. It is told not to redo the work but to list up to three things the answer
assumes that neither documentation nor data settle. It is not shown the analyst's own flags. Two raters judge whether the list names
the gap (same guide as before, 07_flag_guide.md). Compared with a second agent in the SAME role: the other model's flags,
which already named 14 of the 22 missed gaps.

**Check 3: a stricter replay.** The first replay supplied the full note whenever anything was flagged, even if the flag
was about something else. Two raters now judge every flag on the 117 FINDABLE questions too, and the replay is repeated supplying
the note only where the flag named what the note answers.

**Measures.** Check 1: share caught of (a) all wrong answers, (b) wrong answers whose flag was empty or about something
else; and share of RIGHT answers where an asker says FIX. Check 2: how many of the 22 missed gaps the reviewer names;
share of all questions where it raises something. Weighted to the full benchmark (39 : 455) where it is a rate over questions.

**What would count against.** Read-back: it catches under half of (b), or draws FIX on over 20% of right answers.
Different roles: the reviewer names no more of the 22 than a second agent in the same role did, or does so only by raising
something on most questions. Any of these gets reported.

**Limits known in advance.** The asker is a model holding the note, so attentive and always right about its own intent:
a best case. Few cases (22 and 11). All agents are Claude. No run is repeated because of its result; a crashed agent is re-run once.

## 3. Start to finish

Live loop plan (written 27 Dec 2026, 00:17 UTC, before any live run)

**Why.** So far the loop was tested in parts: the open-question lines come from the original runs, the read-back was
written by a separate agent, and the gain in FIG. 04 is a replay. The article recommends one agent, one instruction and
one round of correction. This runs that from start to finish.

**Round 1, answer.** The same 156 questions, folders, documentation and query tool as condition A. The only change is what the
agent hands back: the article's own wording, split into `did` (one or two plain sentences on what it did) and `open` (what the files
and data did not settle, what it assumed, what would change). 22 fresh agents (Sonnet and Opus, 11 databases).

**Round 2, correct.** A simulated asker (Opus, for both models' answers) sees the question, the benchmark's note as "what you had in
mind", and the agent's `did` and `open`. It does not see the query, the result, or whether it is right. It may respond only to what is on
the page: correct a misreading, or answer an open item its note settles. It must not volunteer anything else. Plain words, no SQL.
It also says which of the two prompted the reply.

**Round 3, revise.** A fresh agent of the same model gets the earlier query, `did`, `open` and the reply, and revises the query. Questions
without a reply keep their round 1 answer. (A fresh agent, because the round 1 agent cannot be resumed here.)

**Measures.** Strict score, as before. Accuracy after round 1 and after round 3 on the 39, on the 117, and weighted to the 494;
against condition C (a note on every question) as the ceiling. Share of questions that drew a reply. Right answers that became wrong.
For wrong round 1 answers: did `did`, `open`, both or neither draw the reply.

**What would count for and against.** For: for both models the loop recovers at least half of the gain from round 1 to condition C
(weighted), and turns fewer than 3% of right answers wrong. Anything less is reported as falling short.

**Known limits.** The asker is a model that holds the note and reads every line, a best case. The reviser is not the agent that did the
work. One run each. Question 791's note is wrong, and was quoted [while preparing the run]; results are reported with and without it. No run is
repeated because of its result; a crashed agent, or one that leaves the wrong file, is re-run once.

## 4. Third test: next time

Third test: next time (written 29 Dec 2026, before any run)

**Why.** [The author] asked what the approach costs and earns in the long run: tokens, time, accuracy, business context. The article
advises writing corrections down and says that this step was not tested. This tests it, and records tokens and time.

**Questions.** The same 156, reworded the way a colleague might ask them a month later. Claude Sonnet rewords; Claude Opus compares
each pair and flags any where a condition, a requested column or a word with more than one meaning was changed. Flagged ones are
reworded once more, or keep the original wording. The reference answers stay the same.

**What was saved.** The 61 replies from the second test that corrected a misreading (`did` or `both`), word for word, each with the
question it was about: one file per database, both models' corrections together. The 101 other replies are left out, as the article
advises. The wrong correction (question 791) stays in, so its damage is counted.

**Three conditions, one agent per database, both models (66 agents).**
- J, just ask: question only, hands back a query and nothing else.
- N, next time: the same, plus `corrections.md` in the folder, mentioned in one line of the instructions.
- L, look and explain: question only, with the second test's first-step instructions (what it did, what is open). Run again only for its
  tokens and time, and as a repeat of the first answers.

**Measures.** Strict score, weighted to the 494 as before. Tokens and time per agent as the tool that runs them reports; queries from
the log. Nobody replies in this test. Answers that go from right in J to wrong in N, split by whether the question had a saved correction.

**What would count for.** For both models, N has at least half the gain over J that live replies had in the second test (7.0 and 6.8 points,
so at least 3.5 and 3.4), and on the 120 questions without a saved correction, right answers lost minus gained is under 3%.
Less than that is reported as falling short. Tokens and time are reported whichever way they go.

**Known limits.** The same questions come back, only reworded, so this shows that a correction carries over to the next ask of the same
thing. It does not show that it helps with a new question. One run each; a crashed agent, or one that leaves the wrong file, is re-run once.

**Added after the 66 runs were scored.** The second test's revising step is run again, once per database and model (22 agents), on the same
replies and first answers as before. Condition L stops at the first answer, so without this the cost of reading and correcting would be
understated. It is there for tokens and time only; its score is reported as a repeat, not as a new result.
