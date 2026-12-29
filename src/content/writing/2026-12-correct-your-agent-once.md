---
title: "Correct Your Agent Once"
publication: "Srijan Saket"
date: 2026-12-30
teaser: "When an agent misreads a question, you can put it right in a sentence. I saved those sentences and asked the same questions again. The agents made about seven fewer mistakes per 100, with nobody there to reply."
dek: "When an agent misreads a question, you can put it right in a sentence. I saved those sentences and asked the same questions again, with nobody there to reply. Here is what the corrections earned, what they cost, and which ones are worth writing down."
excerpt: "An agent starts every run from scratch, so it can misread the same question the same way tomorrow. I saved the corrections from one round of replies and gave them to fresh agents. They made about seven fewer mistakes per 100 questions, used slightly fewer tokens, and nobody had to reply. The saved corrections helped only with the questions they were about, and a wrong one did damage every time."
tags: [agents, context-engineering, evaluation]
series: "Questions agents misread"
seriesOrder: 2
thumbnail: "/writing/correct-your-agent-once/plate.svg"
cover: "/writing/correct-your-agent-once/figures/what-it-costs.svg"
socialImage: "/writing/correct-your-agent-once/card.png"
featured: true
---

At Airbnb, the chief executive would ask which city had the most bookings last week, and two teams would sometimes [give different answers](https://medium.com/airbnb-engineering/how-airbnb-achieved-metric-consistency-at-scale-f23cc53dea70). Their tables and definitions differed slightly. Data scientists and engineers spent "countless hours" on such differences, and leaders trusted the data less.

You can settle a question like that in one sentence: this is what we mean by a booking, and this is when the week starts. The trouble is that the sentence gets said once, in a meeting or a chat, and then it's gone.

Agents make this worse. Every run starts from scratch, so an agent that misread your question today can misread it the same way tomorrow.

In [part 1](/writing/ask-your-agent-what-it-couldnt-find/), I put 156 questions from [BIRD](https://bird-bench.github.io/), a public benchmark, to two AI models. They could usually find the data by themselves. What tripped them up far more than its share was a question that could be read two ways. So I had each agent say what it had done and what was still open, with an AI model playing the person who asked. One round of short replies cut the wrong answers by about half.

This post is about those replies. I kept them, and asked the questions again.

<div class="claim">Save each correction where the next agent will look. When the question comes back, it works again without you.</div>

## What it costs, and what it earns

At work the same questions come back, and by then you've corrected some of the answers. So I brought back the 156 questions, lightly reworded, but with any word that could be misread, such as "strongest", left as it was. Fresh agents answered them with nobody to ask. Half of those agents also had a file of the corrections, each beside the question it was about.

<figure class="wide">
  <a class="fig-zoom" href="/writing/zoom.html?f=/writing/correct-your-agent-once/figures/what-it-costs.svg"><picture><source media="(max-width: 700px)" srcset="/writing/correct-your-agent-once/figures/what-it-costs-m.svg" width="400" height="660" /><img src="/writing/correct-your-agent-once/figures/what-it-costs.svg" alt="Three ways of working, averaged over the two models. Just ask: about 11 wrong answers per 100 questions, none of your time, tokens set to 1. Read and correct: about 6 wrong, 22 to 33 minutes of your time, 2 times the tokens. Same questions later, with the corrections on file: about 4 wrong, none of your time, 0.9 times the tokens." width="1000" height="384" loading="lazy" decoding="async" /></picture></a>
  <figcaption><b>Figure 1</b> — Shorter is better in all three columns. The last row is the point: fewest mistakes, none of your time, and no extra tokens. Averages of the two models. Tokens are the units of text an agent reads and writes.</figcaption>
</figure>

**The first time costs more.** Saying what it did, and then revising, took the agent about twice the tokens and twice the time of just answering. Your part is mostly reading: 40 to 67 words with every answer. I put the reading and typing at 20 to 35 minutes for 100 questions. In return, five or six fewer answers were wrong.

**The next time costs less.** The agents with the file made about seven fewer mistakes per 100 than the ones without it. They used slightly fewer tokens, and nobody had to read or reply. That's a little better than the live replies did, partly because the file held what both models had been told.

**The file has limits.** It helped only with the 36 questions it was about. The score on the other 120 didn't move, though there was little left to fix there. So what it saves depends on how often your questions come back.

**A wrong correction does damage every time.** One question asked for the average height of all superheroes. The correction on file divided by every hero, including those whose height was never recorded. That looks wrong to me, and both models followed it anyway. Someone has to look after the file.

<p class="takeaway"><b>Takeaway</b> For 100 questions, an estimated half hour of reading and typing got rid of five or six wrong answers. Saved in a file, the corrections worked again with nobody there to reply.</p>

## Is it worth your time?

That depends on what a mistake costs you. Reading and typing come to 4 to 6 minutes for each mistake avoided. Give every answer a full minute, and it's still under twenty.

So for a quick look, skip all this. If a mistake would cost you more than twenty minutes, read what the agent says it did. And if you already know which word will be misread, say it up front. That's cheaper still.

The stakes go up when an agent acts on its own answer. A person may notice that a list of "at risk" customers looks odd. An agent told to email everyone on it may just send the emails.

## What to write down

Many teams have a name for what people know and never wrote down: tribal knowledge. It's tempting to collect all of it before you start. I'd let the corrections decide instead. In my test only about one question in ten drew one. More than half of those were about things the data or its documentation should have settled, so you might not have thought to write them down.

The corrections fell into five kinds. Who or what counts came up most.

<figure class="wide">
  <a class="fig-zoom" href="/writing/zoom.html?f=/writing/correct-your-agent-once/figures/what-had-to-be-explained.svg"><picture><source media="(max-width: 700px)" srcset="/writing/correct-your-agent-once/figures/what-had-to-be-explained-m.svg" width="400" height="836" /><img src="/writing/correct-your-agent-once/figures/what-had-to-be-explained.svg" alt="Table of five kinds of missing context. Who or what counts, 12 questions: does a driver who finishes a lap behind count as finishing? At work: is someone on a free trial a customer? Which measure a word means, 8: “strongest” as the best overall rating or the best strength score. At work: revenue as booked, billed or paid. How to do the sum, 6: average monthly consumption per customer or for the whole group. At work: churn as a share of which customers. Where the line is, 3: “older than 55” from the 55th birthday or from the 56th. At work: at risk from what point on. Which date, 2: the 2010 season as the one that started that year or ended. At work: this year as calendar or fiscal." width="1000" height="480" loading="lazy" decoding="async" /></picture></a>
  <figcaption><b>Figure 2</b> — Read the last column and think of your own numbers. The squares are 31 of the 36 questions that drew a correction. I set the five kinds, and two Claude models sorted the questions separately. The five they disagreed on are left out. The sample leans towards hard questions, so the squares aren’t shares. The examples from work are mine.</figcaption>
</figure>

When [one group of researchers](https://arxiv.org/abs/2603.20576) asked six companies what they want from their data agents, one gave "Which deals are 'at risk'?" as an example, with its own meaning for the phrase: a deal due to close within 30 days with less than a 50% chance, or an account with billing problems or falling usage.

For the few numbers your team looks at every week, I wouldn't wait for a mistake. Those questions come back most. Write down five things about each: who or what counts, what the words mean, how the sum is done, where the line is, and which dates.

Save each correction with who it applies to, who owns it, and when to check it again, as in the [sketch in part 1](/writing/ask-your-agent-what-it-couldnt-find/). "Strongest" can mean one thing to my team and another to yours. OpenAI's [in-house data agent](https://openai.com/index/inside-our-in-house-data-agent/) already works partly this way. When you correct it, it offers to save the correction, for you or for everyone.

Keep the finished query too. A correction helps when the same question comes back. A finished query can help with new ones. In [one study](https://arxiv.org/abs/2511.10674), also on BIRD, saved queries from half of each database's questions took the other half from about a third right to about half. Don't count on saving tokens, though. In [another](https://arxiv.org/abs/2611.18338), all four ways of reusing old queries got more right, but three of them read more text, not less.

What stays behind is short. All the corrections from my test, each with its question, run to about 2,000 words. A new colleague could read them in ten minutes, and so can the next agent.

<p class="takeaway"><b>Takeaway</b> Write down what you had to correct, not everything you know. Give each one an owner and a date.</p>

## Your data is probably messier than this

BIRD's databases are small, about seven tables each, and every question stays inside one of them. Company data is scattered over warehouses, documents and chat, and someone has to know how the pieces connect. So does pointing matter more there?

When finding is the hard part, yes. [BEAVER](https://arxiv.org/abs/2409.02038) uses real private warehouses, with about 100 tables in each database. Giving the best method the right tables, columns and links between them doubled its accuracy, from 9.5% to 18.9%. In [HERB](https://arxiv.org/abs/2506.23139), where answers are spread over an invented company's documents, meetings, Slack and GitHub, the best agent scored 33 out of 100, and the authors call finding the evidence the main bottleneck.

Saved notes help there too. OpenAI shows its data agent still working on one question after 22 minutes. With notes that led it to the right tables, it took 1 minute 22 seconds. At Meta, [59 short notes](https://engineering.fb.com/2026/04/06/developer-tools/how-meta-used-ai-to-map-tribal-knowledge-in-large-scale-data-pipelines/) about a data pipeline of 4,100 files cut coding agents' tool calls by about 40%, in early tests on six tasks. The engineers also warn that "context that decays is worse than no context at all."

But mess isn't only a search problem. The researchers who asked the six companies built a benchmark from the answers, with the data split across databases whose IDs often don't match. The agents were handed a description of every database, and the best one still got only 57% right. Picking the wrong data explained about one wrong answer in ten. "The dominant challenge," the authors write, "is deciding what to compute and computing it correctly." You can help with the deciding. About half of the wrong answers were slips in the computing, and neither kind of note fixes those.

<p class="takeaway"><b>Takeaway</b> When finding is the hard part, save where to look as well as what you meant. The two kinds of notes do different jobs.</p>

## What I'd do now

<figure class="wide">
  <a class="fig-zoom" href="/writing/zoom.html?f=/writing/correct-your-agent-once/figures/the-loop.svg"><picture><source media="(max-width: 700px)" srcset="/writing/correct-your-agent-once/figures/the-loop-m.svg" width="400" height="580" /><img src="/writing/correct-your-agent-once/figures/the-loop.svg" alt="A loop in five steps. You say what you need it for. The agent looks. The agent hands back two things: what it did and what is still open. You correct what it got wrong in one short message. The correction gets written down, and the next agent reads it before it answers." width="1000" height="300" loading="lazy" decoding="async" /></picture></a>
  <figcaption><b>Figure 3</b> — You do the blue steps and the agent does the black ones. The arrow back is what this post adds.</figcaption>
</figure>

1. **Say what you need it for.** Give the goal, how you'll judge the result, and any word you already know it will misread. Do it at the start. On [short tool tasks](https://arxiv.org/abs/2605.07937), most of the benefit of knowing the goal was gone if it came a third of the way in.
2. **Let it look**, at the data and at the corrections you've saved.
3. **Have it hand back two things:** what it did, and what's still open.
4. **Correct what it got wrong**, in one short message. Give it the question, the first answer and the correction together. Models [do worse](https://arxiv.org/abs/2505.06120) when the details of a task arrive over several messages.
5. **Write the correction down** where the next agent will look: the column's description, the metric's definition, or the instructions file in the repository.

I tested steps two to five, with one shortcut: I told the agents where the corrections were. The first step is my judgement, with other people's evidence.

If you do only one thing, start with the few numbers your team looks at every week.

## What this does not prove

This is one benchmark with small databases, and two models from one company. It says nothing about codebases or piles of documents. No real person took part: a Claude model wrote the corrections, with the benchmark's own note in hand. My minutes come from counting words, not from watching anyone.

The test put the old question beside its correction, and the new question kept the words that had been misread. It shows that an agent uses a correction it's given. It doesn't show that it would find the right one in a long list, or that a correction helps with a new question.

Some of the saved corrections were probably wrong. On at least five questions, the benchmark's note looks wrong to me and the agent's first reading sounder. Leave those five out, and the saved corrections still cut the wrong answers by 51% for Sonnet and 68% for Opus. Treat those notes as wrong, and it's 30% and 39%.

[Part 1](/writing/ask-your-agent-what-it-couldnt-find/#what-this-does-not-prove) covers the limits of the first two tests. What I'd most like to see next is the same thing with a real team, over a few months, with a file somebody has to look after.

<details class="more">
<summary>The numbers for each model</summary>

<div class="table-scroll">

| Per 100 questions | Just ask | Read and correct | Same questions, later |
|---|---|---|---|
| Wrong answers, Sonnet | 12.5 | 6.6 | 5.4 |
| Wrong answers, Opus | 10.0 | 4.6 | 2.6 |
| Your minutes, Sonnet | none | 22 | none |
| Your minutes, Opus | none | 33 | none |
| Tokens, Sonnet | 1× | 2.1× | 0.95× |
| Tokens, Opus | 1× | 1.9× | 0.84× |

</div>

<p class="metric-note"><b>The set-up.</b> The models were Claude Sonnet 5.6 and Claude Opus 5.6. The plans, the prompts, the questions and answers from all three tests, and longer notes on the numbers are <a href="https://github.com/srijansk/srijansk.github.io/tree/main/public/writing/ask-your-agent-what-it-couldnt-find/data">in this folder</a>. “Just ask” is a new run, so it differs a little from the first answers in part 1. The wrong answers and minutes for “read and correct” come from the second test, described in part 1.</p>

<p class="metric-note"><b>Third test.</b> 66 agents, with the plan written before the first run. A third of them wrote the summary as well, to show what that costs. The bar: for both models, saved corrections had to bring at least half of what live replies had brought, and lose no more than 3% of the other questions. The measured gains cleared it, but the low ends of the ranges below don’t. Accuracy rose by 7.2 points for Sonnet and 7.4 for Opus, with 95% intervals of about 1 to 14 and 2.5 to 13. With only the corrections that a model’s own answers had drawn, I estimate 6.9 and 6.4. Without the five doubtful questions, the cut in wrong answers goes from 57% to 51% for Sonnet and from 74% to 68% for Opus. Treat their notes as wrong, and it’s 30% and 39%.</p>

<p class="metric-note"><b>Costs.</b> Tokens are what the tool reports at the end of a run, less the 54,760 every run starts with. With that start left in, the first round takes 2.0 and 1.9 times the tokens of just asking, and the next time 0.99 and 0.91. For Sonnet, that saving could be chance. Reading is counted at 238 words a minute, <a href="https://www.bps.org.uk/research-digest/most-comprehensive-review-date-finds-average-persons-reading-speed-slower">the average across 190 studies</a>, and typing at 40.</p>

</details>
