---
title: "Ask Your Agent What It Couldn't Find"
publication: "Srijan Saket"
date: 2026-12-29
teaser: "Should you point an agent at the right data, or let it look? I tested both on a public benchmark. Pointing helped a little. Saying what the question meant helped far more, and the agent can often tell you what needs saying."
dek: "Should you point an agent at the right data, or let it go and look? On a public benchmark, pointing helped a little and saying what the question meant helped far more. The hard part is knowing what needs saying. The agent can often tell you."
excerpt: "Two AI models were asked to name the strongest player in a football database. One said Lionel Messi. The other gave five names, Didier Drogba among them. Both had read the data correctly. Only one had understood the question. On a public benchmark, saying what a question meant helped far more than pointing at the right table, and the agent could often tell me what needed saying."
tags: [agents, context-engineering, evaluation]
series: "Questions agents misread"
seriesOrder: 1
thumbnail: "/writing/ask-your-agent-what-it-couldnt-find/plate.svg"
cover: "/writing/ask-your-agent-what-it-couldnt-find/figures/where-vs-meaning.svg"
socialImage: "/writing/ask-your-agent-what-it-couldnt-find/card.png"
featured: true
---

Two AI models were asked to name the strongest player in a football database. One said Lionel Messi. The other gave five names, Didier Drogba among them.

Both had read the data correctly. Messi has the highest overall rating. The other five share the top score for physical strength. The person who wrote the question meant the best player, and the question didn't say so.

That mix-up is harmless. Others are expensive. For two years, Facebook [overstated](https://techcrunch.com/2016/09/22/facebook-miscalculation-significantly-inflated-average-video-view-times-for-years/) how long people watched its videos on average, by 60 to 80% on one ad agency's estimate. The average was meant to cover everyone who had played a video. It had been divided by only those who stayed for three seconds or more. Advertisers sued, claiming that the error was far bigger, and Facebook [agreed to pay $40 million](https://fortune.com/2019/10/07/facebook-lawsuit-settlement-inflated-video-data-advertisers/) to settle, though it said the case had no merit.

No AI was involved. But an agent can make the same kind of mistake on any ordinary question: the sum is right, and it answers a different question from the one you asked. You get a clean table and no error message.

The usual advice is to give agents more context. I wanted to know which context is worth a person's time, so I tested it on a public benchmark. This is where I ended up.

<div class="claim">If the agent can find the data by itself, let it. Spend your time on how it read your question: have it tell you, and correct what it got wrong.</div>

Here is what that looks like with the football question.

<figure class="wide">
  <a class="fig-zoom" href="/writing/zoom.html?f=/writing/ask-your-agent-what-it-couldnt-find/figures/the-exchange.svg"><picture><source media="(max-width: 700px)" srcset="/writing/ask-your-agent-what-it-couldnt-find/figures/the-exchange-m.svg" width="400" height="1018" /><img src="/writing/ask-your-agent-what-it-couldnt-find/figures/the-exchange.svg" alt="Two panels. On the left the agent answers “Who is the strongest player in the database?” with five names. Under the answer it says what it did: it returned every player who reached the highest strength score. Under that it says what is still open: by overall rating it would be a different measure altogether. On the right the person replies “By strongest I meant the highest overall rating, not the strength score.” The new answer is Lionel Messi, and the correction can be saved for next time with who it applies to, an owner and a date to check it again." width="1000" height="526" loading="lazy" decoding="async" /></picture></a>
  <figcaption><b>Figure 1</b> — The agent’s words, the reply and the new answer come from the test, with one cut marked by dots. I tidied the question, and the screen is a sketch. Part 2 covers the saving.</figcaption>
</figure>

To get the left side, end your request with something like this. It's close to the wording I tested.

> Before you finish, say in one or two plain sentences what you did: what you counted, what you left out, and how you read any word that could mean two things. Then list anything the files and data did not settle, what you assumed, and what would change if you're wrong.

I tried that on 156 questions, with an AI model playing the person who asked. One round of short replies cut the wrong answers by about half. This post is about that round. [Part 2](/writing/correct-your-agent-once/) is about what happens when you save the corrections.

## Two kinds of context

Ask a friend to stop at the shop and pick up "the usual". Directions will get them to the shop. They won't tell your friend what the usual is.

Context for agents comes in the same two kinds. One is **where to look**: which repository, which table, which document. The other is **what you mean**: which definition, which version, what counts as done. One question from the test shows the difference.

<figure class="wide">
  <a class="fig-zoom" href="/writing/zoom.html?f=/writing/ask-your-agent-what-it-couldnt-find/figures/one-question.svg"><picture><source media="(max-width: 700px)" srcset="/writing/ask-your-agent-what-it-couldnt-find/figures/one-question-m.svg" width="400" height="744" /><img src="/writing/ask-your-agent-what-it-couldnt-find/figures/one-question.svg" alt="One question answered three ways: which team won the most away matches in Scotland’s Premier League in the 2010 season? Two seasons fit. In 2009/10 Rangers and Celtic won 11 away matches each. In 2010/11 Rangers won 16. With only the question, both models answered Rangers. Told the exact tables and columns, both answered Rangers again. Given the asker’s note, both answered Rangers and Celtic, which is what the asker meant." width="1000" height="470" loading="lazy" decoding="async" /></picture></a>
  <figcaption><b>Figure 2</b> — One question from the test, tidied, with the answer both models gave each time.</figcaption>
</figure>

A football season starts in one year and ends in the next, so "2010" fits two of them. Both models picked the later one and answered Rangers. Telling them the exact tables and columns changed nothing, because they had already found them. The person who asked meant the earlier season, when Rangers and Celtic were level. Nothing in the database says so.

People who build with agents talk about "bringing your own context", and the advice on which kind to bring pulls in two directions. Boris Cherny, who created Claude Code, [said in an interview](https://officechai.com/ai/giving-ai-final-goals-works-better-than-creating-detailed-and-specific-workflows-claude-code-creator-boris-cherny): "Don't try to give it a bunch of context upfront. Give it a tool so that it can get the context it needs." Anthropic's [guide to the same tool](https://code.claude.com/docs/en/best-practices) says that naming the file and saying what "fixed" looks like up front usually saves you a round of corrections.

I started out on the side of location. On one project I joined, the same logic existed in several versions, in separate repositories, and I had to ask someone who had worked on them which one was right. I concluded that people should point agents to the right repository and let them do the rest. Then I tested it.

## The test

[BIRD](https://bird-bench.github.io/) is a public benchmark of plain-English questions about real databases. Nearly every question comes with a short note that says what it means, which I'll call the asker's note. An audit found [errors in about half](https://arxiv.org/abs/2601.08778) of the part I wanted, so I used [the corrected version](https://huggingface.co/datasets/uiuc-kang-lab/arcwise-plat), about 500 questions. A script marked each answer right or wrong against the benchmark's own.

For 39 of those questions, nothing in the database or its documentation could tell you what the asker meant. That's a judgement: two Claude models checked each note, and I counted a question if either said so. I took all 39 and a random 117 of the others, spread over all 11 databases, and had each one answered four ways: on its own, with the exact tables and columns, with the asker's note, and with both. The analysts were two Claude models, Sonnet and the larger Opus, free to read the documentation and query the database.

Claude also built and ran the experiment for me. What would prove the idea wrong was written down before the first run, and separate Claude agents checked the numbers afterwards.

## Meaning helped more than location

<figure class="wide">
  <a class="fig-zoom" href="/writing/zoom.html?f=/writing/ask-your-agent-what-it-couldnt-find/figures/where-vs-meaning.svg"><picture><source media="(max-width: 700px)" srcset="/writing/ask-your-agent-what-it-couldnt-find/figures/where-vs-meaning-m.svg" width="400" height="860" /><img src="/writing/ask-your-agent-what-it-couldnt-find/figures/where-vs-meaning.svg" alt="Dot plot of accuracy. On the 39 questions the data couldn’t settle, Sonnet and Opus score 36% and 44% with only the question, 51% and 59% when told where to look, 85% and 87% with the asker’s note, and 90% and 87% with both. On the 117 questions the data could settle, they score 90% and 91%, 93% and 93%, 96% and 98%, and 97% and 96%." width="1000" height="500" loading="lazy" decoding="async" /></picture></a>
  <figcaption><b>Figure 3</b> — Further right is better. On the left-hand questions, the big jump comes with the asker’s note, not with where to look. Each mark is one model with one kind of help.</figcaption>
</figure>

On the 117 ordinary questions, both models were right about 90% of the time with no help at all. They found the tables themselves.

On the other 39 they were wrong more often than right. The exact tables and columns removed about a quarter of those mistakes. The asker's note removed about three quarters. The note also did more on the ordinary questions, where there was less to fix.

Questions like these are rare, but they do a lot of the damage: 8% of the benchmark, and over a third of the wrong answers. The rest went wrong for other reasons, such as giving a fraction where a percentage was wanted.

It made me reread my own story. An agent would probably have found every one of those versions. What my colleague gave me was which one *counted*.

<p class="takeaway"><b>Takeaway</b> Where the data couldn’t settle a question, pointing at the right place fixed about a quarter of the mistakes. Saying what the question meant fixed about three quarters.</p>

## The agent usually knew

I had also asked each agent to add a few words whenever a question left something open.

<figure class="wide">
  <a class="fig-zoom" href="/writing/zoom.html?f=/writing/ask-your-agent-what-it-couldnt-find/figures/named-the-gap.svg"><picture><source media="(max-width: 700px)" srcset="/writing/ask-your-agent-what-it-couldnt-find/figures/named-the-gap-m.svg" width="400" height="500" /><img src="/writing/ask-your-agent-what-it-couldnt-find/figures/named-the-gap.svg" alt="Unit chart of the 39 questions the data couldn’t settle. Sonnet wrote down the missing point on 31, raised something else on 6 and raised nothing on 2. Opus wrote it down on 25, raised something else on 5 and raised nothing on 9." width="1000" height="372" loading="lazy" decoding="async" /></picture></a>
  <figcaption><b>Figure 4</b> — Blue means the agent had written down the very thing it needed to ask, by the judgement of two Claude models checking separately. It doesn’t mean the answer was right.</figcaption>
</figure>

With nothing but the question, Sonnet had written down the missing point on 31 of the 39, and Opus on 25. Here are three of their lines, from questions about football, superheroes and a motor race:

- "'2010 season' could be 2009/2010 or 2010/2011; used 2010/2011"
- "'blue' could mean skin or eye colour; chose skin"
- "whether lapped finishers count as completing"

A good new colleague would bring you the same questions. The agents had them ready, then guessed, because nobody was there to ask.

Across the whole benchmark it was less tidy. Just over half of the wrong answers came with the right question attached, and plenty of right answers came with questions nobody needed to settle. But when an agent raised nothing at all, it was right 97 to 98% of the time.

<p class="takeaway"><b>Takeaway</b> When a question was missing something, the agent had usually written down what. Nobody had asked to see it.</p>

## Does it work from start to finish?

So I ran a second test, from the question to the corrected answer. Fresh agents answered the same 156 questions. With each answer they handed back the two things I suggested at the top: what they did, and what was still open. A Claude model played the person who asked. It knew what the question was meant to ask, saw only those two things and not the answer itself, and could send one short reply in plain words. A fresh agent then revised the answer.

<figure class="wide">
  <a class="fig-zoom" href="/writing/zoom.html?f=/writing/ask-your-agent-what-it-couldnt-find/figures/one-round-of-replies.svg"><picture><source media="(max-width: 700px)" srcset="/writing/ask-your-agent-what-it-couldnt-find/figures/one-round-of-replies-m.svg" width="400" height="470" /><img src="/writing/ask-your-agent-what-it-couldnt-find/figures/one-round-of-replies.svg" alt="Bar chart of wrong answers per 100 questions. Sonnet: 13.5 on its first answers, 6.6 after one round of short replies, 5.2 with a full note on every question. Opus: 11.3, 4.6 and 2.6." width="1000" height="352" loading="lazy" decoding="async" /></picture></a>
  <figcaption><b>Figure 5</b> — Shorter is better. One short reply (blue) gets most of the way to a full note on every question (last bar). Estimated for the whole benchmark from 156 questions, with a model playing the person who replies.</figcaption>
</figure>

On the season question, both models picked 2010/11 again and said so. One reply read, in full: "I meant the 2009/2010 season." Both came back with Rangers and Celtic.

Only the corrections mattered. For every 100 questions, 10 to 12 replies corrected something the agent had misread, and those did all the fixing, though about one corrected answer in four still came back wrong. Another 28 to 35 confirmed a guess or added a detail, and none of those changed an answer. So write back only when it got you wrong.

The agent also follows you when you're wrong. For the average height of all superheroes, the asker's note divides by every hero, including those whose height was never recorded. In the first test, both models had the right average until they were given the note. Then both pointed out the problem and used the note's formula anyway. I doubt the notes on five more questions. What that does to these numbers is at the end.

<p class="takeaway"><b>Takeaway</b> In this simulation, one round of short replies cut the wrong answers by about half. The agents also followed the asker’s mistakes.</p>

## What if it never asks?

An agent can only ask about a gap it has noticed, and what it notices changes from run to run. One question was about schools in Riverside, California. Riverside is a city, a county and a school district. In the first test, Sonnet had written that down. In the second, it didn't. It sent back 59 schools and one open point, about a column that was mostly blank. But its summary began "Listed Riverside County schools", and the person had meant the school districts with that name. One short reply brought the list down to 6.

That's why the request at the top asks for two things. The open questions cover the gaps the agent noticed. What it did, in plain words, lets you catch the ones it didn't. Thariq Shihipar's [field guide to Claude Fable 5](https://claude.com/blog/a-field-guide-to-claude-fable-finding-your-unknowns) calls these unknown knowns: things "so obvious I'd never write it down, but would recognize it if I saw it".

In the second test, the replies fixed 41 wrong answers. The model playing the person who asked said the summary had given the misreading away every time. In 37 of the 41, the agent had raised it as an open point too. So if you read only one of the two, read what it did. It's about half the reading.

It won't catch everything. Of the 68 answers that were wrong at first, 15 drew no correction, because nothing the agent wrote looked off. And nothing here finds the true unknown unknowns, the gaps that neither of you can see. For those, have the agent reproduce a number you already trust, such as last month's revenue.

<p class="takeaway"><b>Takeaway</b> An agent can’t ask about a gap it didn’t notice. Have it say what it did, in plain words, and read that first.</p>

## What I'd do now

1. **Let it look.** Point only when finding is the hard part, or when you know which version counts. If your data is spread over many systems, [part 2](/writing/correct-your-agent-once/#your-data-is-probably-messier-than-this) has the evidence that pointing matters more there.
2. **Have it hand back two things:** what it did, and what's still open. The request near the top of this post is enough. On a long job, ask how it reads the request before it starts building.
3. **Read what it did first.** That is where the misreadings nobody noticed show up.
4. **Correct what it got wrong**, in one short message, and only then. If you don't know the answer either, pass the question to someone who does.

This isn't free. The extra round took the agent about twice the tokens, and I put your reading and typing at 4 to 6 minutes for each mistake it avoided. So skip it for a quick look, and use it when a mistake would cost you more than that.

The corrections are also worth keeping. [Part 2](/writing/correct-your-agent-once/) tests what they do when the same questions come back.

## What this does not prove

This is one benchmark with small databases, and two models from one company. It says nothing about codebases or piles of documents. The benchmark has been public for years, so the models may have seen parts of it.

No real person took part. A Claude model played the asker, with the note in hand, and read every line. Real people are busier, they disagree with each other, and sometimes they don't know the answer either. My minutes come from counting words, not from watching anyone.

The same two models answered the questions, sorted them and judged what the agents had written, and they often disagreed. The gap between the note and the pointer comes from the 21 questions that both had put in the hard group. On the other 18, the two were about level.

The benchmark isn't always right either. On at least five questions, the asker's note looks wrong to me and the agent's first reading sounder. One note leaves "London, UK" out of the United Kingdom. Leave those five out, and the replies still cut the wrong answers by 47% for both models. Count the agent's first reading as right on all five, and the cut shrinks to 30% for Sonnet and 14% for Opus.

I'd like to see this repeated with real people and real company data. Until then, when an agent hands you a clean table, ask how it read the question before you ask whether the number is right.

<details class="more">
<summary>One agent or several?</summary>

One is enough, as long as a person reads what comes back. When a wrong answer is expensive, get a second look. It doesn't seem to need a special role: of the 22 gaps the first agents missed, out of 78, the other model doing the same job named 14, and a reviewer told only to hunt for assumptions named 11. Just don't take agreement as proof. When both models were wrong, they gave the same wrong answer about three times in four.

</details>

<details class="more">
<summary>The numbers behind both tests</summary>

<p class="metric-note"><b>First test.</b> The models were Claude Sonnet 5.6 and Claude Opus 5.6. The plans, the prompts, the questions and answers from both tests and the one in part 2, and longer notes on the numbers are <a href="https://github.com/srijansk/srijansk.github.io/tree/main/public/writing/ask-your-agent-what-it-couldnt-find/data">in this folder</a>. On the 39 questions, Sonnet got 33 right with the note against 20 with the pointer (exact McNemar p = 0.004), and Opus 34 against 23 (p = 0.007). Resampling whole databases, the 95% interval for that gap is about 11 to 53 points for Sonnet and 10 to 46 for Opus. Notes often name a column, so they carry some location, and the pointer came from the reference answers, so it carries some meaning. The benchmark is BIRD Mini-Dev, corrected as Arcwise-Plat, CC BY-SA 4.0. Benchmark-wide figures weight the two groups back to 39 and 455.</p>

<p class="metric-note"><b>How the 39 were picked.</b> I picked them for what their notes held, and many of those notes spell out a formula. The second test takes the formulas away: there the help came in plain words, and only after the agent had answered.</p>

<p class="metric-note"><b>Second test.</b> One run per model, with Opus as the asker for both. Accuracy rose by 7.0 points for Sonnet and 6.8 for Opus, with 95% intervals of about 2 to 12 and 1.5 to 14. Of 68 wrong first answers, 53 drew a correction, and 41 of those came back right. Two of 244 right answers turned wrong, both on the superhero question. A second try alone would not have done this: of the 69 answers that were wrong in the first test, 58 were wrong again before any reply.</p>

<p class="metric-note"><b>Real people.</b> The evidence on real people is mixed. People who could edit a tool's plain-language steps got <a href="https://arxiv.org/abs/2409.06178">85% of their finished tasks right</a>, when its first query was right 48% of the time. In <a href="https://arxiv.org/abs/2402.07304">another study</a>, explanations made no significant difference.</p>

</details>
