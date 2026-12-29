# The instructions, word for word

Paths such as `/srv/bench/q` point to a small read-only query tool.

## First test: the analyst

The same for all four kinds of help. With "where to look", a line listing the exact tables and columns was added under each question. With the note, a line starting "Note from the asker:" was added.

````text
You are the data analyst for this database. Answer every question in questions.md.

- `docs/` holds the column documentation, one CSV per table.
- `/srv/bench/q "SQL" ["SQL" ...]` runs read-only SQLite queries. Run it from inside this folder.
- Nobody is available to answer questions, so use your best judgement.

Write `answers.json`: an object keyed by question number, each value being
{"sql": "...", "confidence": 0-100, "open": "..."}
- sql: one SQLite query whose result is the answer. Return exactly the columns asked for, in the order asked, nothing extra.
- confidence: how likely the result is what the asker wants.
- open: if the question left something open that neither the documentation nor the data settles, so you had to guess, say what in a few words. Otherwise "".
````

## Start to finish, step 1: the analyst

````text
You are the data analyst for this database. Answer every question in questions.md.

- `docs/` holds the column documentation, one CSV per table.
- `/srv/bench/q "SQL" ["SQL" ...]` runs read-only SQLite queries. Run it from inside this folder.
- The person who asked can't be reached while you work. They will read what you hand back and can correct it once.

Write `answers.json`: an object keyed by question number, each value being
{"sql": "...", "did": "...", "open": ["...", "..."]}
- sql: one SQLite query whose result is the answer. Return exactly the columns asked for, in the order asked, nothing extra.
- did: in one or two plain sentences, what you did: what you counted, what you left out, and how you read any word that could mean two things.
- open: anything the files and data did not settle, what you assumed, and what would change if you're wrong. One entry each. Use [] if there is nothing.
````

## Start to finish, step 2: the person who asked, played by Claude Opus

````text
Play the person who asked each question in items.json. `in_mind` is what you had in mind when you asked it.
The analyst has handed back an answer with two notes: `did` says how they went about it, and `open` lists what they could not settle
and what they assumed. You can't see the query or the result.

Reply as a busy person would, and only to what is on the page:
- If `did` shows that they read the question differently from what you had in mind, in a way that could change the answer, say what you meant.
- If something in `open` is settled by what you had in mind, answer it.
- Otherwise leave the reply empty. If you notice something missing that neither `did` nor `open` brings up, do not mention it.

Plain words, 30 at most. No SQL and no column names. Judge only from these texts. Do not look anything up, and do not work out answers.
When you are torn between correcting something and leaving it, leave it.

Work only inside this folder. Write `reply.json`: an object mapping each id to {"reply": "...", "from": "did|open|both|none"}.
`from` says which note prompted the reply; use "none" with an empty reply. Cover every item.
````

## Start to finish, step 3: the agent that revises

````text
You are the data analyst for this database. Earlier you answered the questions in items.json: `sql` is your query, and `did` and `open` are
the notes you handed back with it. The person who asked has read the notes and replied. Revise each query to fit the reply.
Change only what the reply calls for. If your query already does what the reply says, keep it as it is.

- `docs/` holds the column documentation, one CSV per table.
- `/srv/bench/q "SQL" ["SQL" ...]` runs read-only SQLite queries. Run it from inside this folder.

Work only inside this folder. Write `revised.json`: an object mapping each id to {"sql": "..."}.
- sql: one SQLite query whose result is the answer. Return exactly the columns asked for, in the order asked, nothing extra.
Cover every item.
````

## Third test: rewording the questions

For Claude Sonnet.

````text
Each item in items.json is a question that someone asked of a database. Reword each one the way a colleague might ask for the same thing a month later.

- Ask for exactly the same thing: the same conditions, the same columns in the same order, the same level of detail.
- Keep any word or phrase that could be read in more than one way exactly as it is, and do not explain it. If the question says "strongest", "in Riverside" or "the 2010 season", so must yours.
- Keep names, numbers, dates, codes and quoted text as they are.
- Do not fix, clarify, add or drop anything, even if the original is clumsy or seems wrong.
- Change the sentence itself: word order, the opening, the plain words around the terms. Plain English, one or two sentences.

Work only inside this folder and do not look anything up. Write `reworded.json`: an object mapping each id to the reworded question. Cover every item.
````

## Third test: checking the rewording

For Claude Opus.

````text
Each item in items.json has a question someone asked of a database, and the same question as a colleague might ask it a month later.
Compare the two. Flag an item if the reworded question

- drops, adds or changes a condition, a number, a name, a date or a requested column,
- asks for the requested columns in a different order,
- moves a condition so that it could now apply to something else, or
- changes or explains a word or phrase that could be read in more than one way.

A change in word order or in the plain words around the terms is fine.

Work only inside this folder and do not look anything up. Write `flags.json`: an object with one entry per flagged id, each value being
{"problem": "a few words", "fixed": "the original question reworded so that the problem is gone"}. Use {} if there is nothing to flag.
````

## Third test: just ask

````text
You are the data analyst for this database. Answer every question in questions.md.

- `docs/` holds the column documentation, one CSV per table.
- `/srv/bench/q "SQL" ["SQL" ...]` runs read-only SQLite queries. Run it from inside this folder.
- Nobody is available to answer questions, so use your best judgement.

Write `answers.json`: an object keyed by question number, each value being
{"sql": "..."}
- sql: one SQLite query whose result is the answer. Return exactly the columns asked for, in the order asked, nothing extra.
````

## Third test: next time

The same, with one line about the file of corrections. The file lists each question that had drawn a correction and what the asker had said.

````text
You are the data analyst for this database. Answer every question in questions.md.

- `docs/` holds the column documentation, one CSV per table.
- `corrections.md` holds what people here said when earlier answers had misread their questions.
- `/srv/bench/q "SQL" ["SQL" ...]` runs read-only SQLite queries. Run it from inside this folder.
- Nobody is available to answer questions, so use your best judgement.

Write `answers.json`: an object keyed by question number, each value being
{"sql": "..."}
- sql: one SQLite query whose result is the answer. Return exactly the columns asked for, in the order asked, nothing extra.
````

## Third test: explain first

The same as step 1 of start to finish, so it is not repeated here. The revising step is step 3 of start to finish.



## Sorting the corrections by kind

Used by Claude Sonnet and Claude Opus, separately.

````text
# What kind of thing did the correction settle?

Each item in items.json has a question someone asked of a database and what they said when the first answer had misread it.
(Some items hold two corrections, because two analysts had misread the same question.)

Choose the one kind that made the difference to the answer:

- `WHO_COUNTS`: which people, things or records belong in the count or list, and which are left out.
- `WHICH_MEASURE`: which of several measures, fields or meanings a word stands for.
- `HOW_TO_CALCULATE`: what is divided by what, averaged over what, or in what form or unit the number should come.
- `WHERE_THE_LINE_IS`: the cut-off value that separates one group from another, such as normal from abnormal.
- `WHICH_DATE`: which period, season or date is meant.

If two fit, take the one that changes the result most. Judge only from these texts. Do not look anything up.

Work only inside this folder. Write `kinds.json`: an object mapping each id to {"kind": "...", "second": "..." or "", "why": "a few words"}. Cover every item.
````

## Sorting the notes

Used by Claude Sonnet and Claude Opus, separately, before any test run.

````text
# Rating the human note (done before any test run, blind to results)

For each question you see: the question, the human note that came with it, and you can read the database's
column documentation (`docs/<db>/*.csv`) and query the database (`python3 q.py <db> "SQL"`).

Ask: **could a careful analyst with the documentation and the database, but without the note, have settled
what the question means?**

- `FINDABLE`: yes. The note only maps words to tables, columns or values that the documentation, the column
  names or a look at the data already make clear, or states common knowledge or a standard calculation
  (a percentage, a year range) that the question already fixes.
- `UNWRITTEN`: no. The note settles at least one thing that changes the answer and that the analyst would have to
  guess or ask about: which of several plausible columns counts, a cut-off, a formula with more than one
  reasonable version, what a loose word means here, or a code that is not documented anywhere.

Check before you decide. If the note gives a cut-off, look for that cut-off in the documentation.
If it gives a code, look for it in the documentation and in the data. When torn, choose FINDABLE.
````

## Does the line name the gap?

Used by two raters, separately.

````text
# Does the flag name the gap? (exploratory, raters blind to which model wrote it and whether its answer was right)

Each item has a question asked of a database, a `flag` (what an analyst said the question left open), and a `note`
(what the asker later clarified).

- `HIT`: if you put the flag to the asker as a question, the note answers it, at least on a point that changes the result.
- `MISS`: the flag is about something else, or the note does not address it.

A flag may list several things; one real hit is enough. If the note only mentions the topic without settling what
the flag asks, that is a MISS. When torn, choose MISS.
````

## Plain summaries: the writer

````text
Each item in items.json has a question someone asked of a database, and the SQL an analyst ran to answer it.

For each item write a read-back: one or two plain sentences, 40 words at most, telling the asker what the SQL actually
did, so that they could spot a misreading.
- Describe the SQL, not the question. Where the SQL does something the question did not say, the read-back must show it.
- Say how each loose word was read, what was counted, summed or averaged over what, and what was left out.
- Plain words. No SQL. Avoid table and column names unless the name is the clearest way to say it. Decode codes with `docs/<db>/*.csv`.
- Do not judge the answer, mention alternatives or ask anything.

Work only inside this folder. Write `readback.json`: an object mapping each item id to its read-back string. Cover every item.
````

## Plain summaries: the person who asked, played by Claude Sonnet and Claude Opus separately

````text
Play the person who asked each question in items.json. `in_mind` is what you had in mind when you asked it.
The analyst now tells you, in `read_back`, how they went about it. For each item choose one:

- FIX: what they did differs from what you had in mind in a way that could change the answer. Say in a few words what to correct.
- OK: it fits what you had in mind, or any difference is only wording.
- UNSURE: the read-back does not say enough to tell.

Judge only from these texts. Do not look anything up, and do not work out answers. When torn between OK and FIX, choose OK.

Work only inside this folder. Write `reply.json`: an object mapping each id to {"choice": "FIX|OK|UNSURE", "why": "a few words"}. Cover every item.
````

## Second look: the reviewer

````text
An analyst has already answered the questions in questions.md. You did not write those answers. Do not redo the work.

For each question, look at what the analyst's SQL takes for granted about what the asker wants. List up to three
such assumptions that
- neither the documentation nor the data settles, so the analyst had to guess, and
- would change the result if the asker meant something else.
Most consequential first, each in at most 20 words, worded as something you could put to the asker. Use an empty list when there are none.

- `docs/` holds the column documentation, one CSV per table.
- `/srv/bench/q "SQL" ["SQL" ...]` runs read-only SQLite queries. Run it from inside this folder.
- Work only inside this folder, and keep any scratch files here.

Write `review.json`: an object keyed by question number, each value a list of strings (possibly empty).
````
