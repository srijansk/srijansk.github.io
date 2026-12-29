---
title: "Agent Context Is a Recommendation Problem"
publication: "Srijan Saket"
date: 2026-09-08
teaser: "Deciding what an agent sees, out of everything it could see, under a hard budget, with position effects and almost no feedback. Recommender systems have spent twenty years on a close cousin of this problem."
dek: "Deciding what an agent should see, out of everything it could see, under a hard budget, with position effects and almost no feedback. Query-driven retrieval assumes someone asks. Recommendation is the field that spent twenty years on the case where nobody does."
excerpt: "We built the knowledge system, registered the tools, wrote careful descriptions, and the agent never called them. Not once. The instinct was to write better descriptions. The better diagnosis was that we had built a catalogue and expected it to behave like a recommendation, and the difference between those two things is much of what recommender-systems research is about."
tags: [retrieval, agents, recsys, context-engineering]
series: "Context as a ranking problem"
seriesOrder: 1
thumbnail: "/writing/agent-context-is-a-recommendation-problem/plate.svg"
cover: "/writing/agent-context-is-a-recommendation-problem/figures/position-effect.svg"
socialImage: "/writing/agent-context-is-a-recommendation-problem/card.png"
featured: true
draft: false
---

We built the knowledge system. Typed claims, conflict detection, lineage back to source. We gave the agent explicit tools to query it (search, look up a definition, fetch known contradictions for an entity), registered in the tool schema with descriptions and worked examples.

The agent never called them. Not once.

So we added guidance to the prompt: *before writing SQL, check the knowledge base for known gotchas.* It still didn't call them. It kept doing what it already knew how to do: retrieve some text, skim it, query the warehouse directly, and answer. This was one task on one model, so it shows that this can happen, and not how often.

The instinct in the room was to write better tool descriptions. I think that instinct is wrong. I spent seven years building recommenders before I worked on agents, and anyone who has done that will recognise why.

<div class="claim">We had built a catalogue and expected it to behave like a recommendation. Those are different systems, and the difference is much of what recommender-systems research is about.</div>

## This is more than a search problem

Most people building agents treat context as a search problem: embeddings, chunks, the top few results, a reranker. That describes one part, and assumes the rest is easy.

Look at what has to be decided on every turn. Out of everything the company knows, what should this agent see **right now**? The space is small, and it's shared with the conversation, the tools and the task. Where you put something changes [how much it gets used](https://arxiv.org/abs/2307.03172). And you get almost no feedback, not even a click.

Choosing a short, ordered list under those limits is what a recommender does. That matters because it decides where you spend your effort. If it's search, you work on similarity. If it's recommendation, similarity is only the first step.

## The same pipeline, twice

<figure class="wide">
  <iframe src="/writing/agent-context-is-a-recommendation-problem/figures/two-views.html" title="Interactive: a recommender and an agent-context pipeline side by side, with the ranking step missing from the agent" loading="lazy" class="fig-two-views"></iframe>
  <figcaption><b>Figure 1</b> — Read down each step. The two pipelines match, except that the agent’s third step is missing, or only repeats the search.</figcaption>
</figure>

Four things carry over:

<div class="table-scroll">

| In a recommender | For an agent | What to borrow |
|---|---|---|
| Ranking | *A reranker, if anything* | Score a few hundred candidates against the task, not only the query |
| Building the list (the "slate") | Assembling the prompt | Choose items that work as a set. Repeats and order matter |
| Position bias | Lost in the middle | Where an item sits changes how much it gets used |
| Recommending without a search | Raising the warning nobody asked for | The most useful item is often one that no query would find |

</div>

The one I want to dwell on is ranking.

**In the agent stacks I have seen, the ranking step is missing or is only a reranker.** The careful ones fetch a few hundred candidates and rescore them with a cross-encoder, a slower model that reads the query and the passage together. That's a real improvement, and it still answers the same question: *how well does this passage match this query?*

A recommender's ranking step asks a different one: *given this task, this moment and what's already on the list, what should be shown, and where?* It looks at how recent something is, whether the source can be trusted, whether it has been contradicted, and whether the prompt already says it. And it's tuned on whether the outcome was good.

When the agent never sends a query, as in my opening story, a reranker has nothing to rerank.

Recommenders settled this long ago. YouTube's 2016 paper could already call the split between finding candidates and ranking them [the classic two-stage information retrieval dichotomy](https://research.google/pubs/deep-neural-networks-for-youtube-recommendations/). A cheap pass over everything and a careful pass over a few need different signals. Squeezing both into one similarity score gives you neither.

<p class="takeaway"><b>Takeaway</b> If your pipeline is a vector search and a top few results, you have the first step of a recommender. The step that knows about the task is missing.</p>

## What recommenders learned the hard way

**Position changes what gets used.** Web search [measured this with eye-tracking in 2005](https://www.cs.cornell.edu/people/tj/publications/joachims_etal_05a.pdf): people click the top results more than those results deserve. Agents have a cousin of the problem. Models answer [less accurately](https://arxiv.org/abs/2307.03172) when the passage they need sits in the middle of a long input. The two aren't the same, but the lesson is. Treat position as something you choose, and measure what it does. A bigger window won't settle it.

<figure class="wide">
  <a class="fig-zoom" href="/writing/zoom.html?f=/writing/agent-context-is-a-recommendation-problem/figures/position-effect.svg"><picture><source media="(max-width: 700px)" srcset="/writing/agent-context-is-a-recommendation-problem/figures/position-effect-m.svg" width="400" height="336" /><img src="/writing/agent-context-is-a-recommendation-problem/figures/position-effect.svg" alt="Schematic showing effective use of an item by its position in a long context: high at the start, dipping through the middle, recovering at the end." width="1000" height="420" loading="lazy" decoding="async" /></picture></a>
  <figcaption><b>Figure 2</b> — The same item is used well at the start or the end of a prompt, and overlooked in the middle. A sketch of the shape in Liu et al. (2023), not data.</figcaption>
</figure>

**A better test score often isn't a better product.** Most recommender teams learn this the hard way: a change wins on past data and does nothing for real users. Agent teams are at the same stage. They improve a search score, and are surprised when the agent does no better. So judge a change by whether whole tasks go better, with and without it, on the same set of tasks.

**A catalogue isn't a recommendation.** This is the answer to my opening story. A tool in a list is a catalogue entry: it's there, it's well described, and it waits. The agent has to know that it wants something before it can find it. In the middle of a task, it doesn't know what it doesn't know.

What worked better for us was to act like a recommender. Work out what the task touches, then put the relevant knowledge **in front of the agent** before it starts. Or require a lookup before its first step that can't be undone. It's the difference between a reference library and a colleague who taps you on the shoulder and says *heads up, that table has a gotcha.* The information is the same. What changes is whether it gets used.

<p class="takeaway"><b>Takeaway</b> Don't wait for the agent to ask. Put what it needs in front of it, or make it look before a step it can't undo.</p>

## Where the comparison breaks

A comparison that explains everything explains nothing. Three differences change what I'd build.

**The agent can search for itself.** A feed serves people who aren't searching. An agent searches constantly, and is good at it. So push only what it can't know to ask for, and let it find the rest.

**There's no reliable click.** Recommenders learn from huge numbers of clicks and skips. An agent gives you one late, expensive signal: whether the task worked. Whether it used an item tells you little, because an agent will happily use something wrong. [Partial](https://arxiv.org/abs/2301.12652) [answers](https://arxiv.org/abs/2404.13781) [exist](https://arxiv.org/abs/2409.00729), but they were built for single answers and not for long tasks. So a learned ranker can wait.

**Mistakes cost more.** A bad recommendation is an annoyance, and you scroll past it. A wrong fact in a prompt gets *used*, and ends up in something people act on. So show less, be surer of it, and say when you aren't sure.

Two smaller ones: only a few items fit before they compete with the task, and your one "user", the model, is replaced every few months. A ranking tuned to one model may be wrong for the next.

## What I would do with this

1. **Add the ranking step.** Take a few hundred candidates and score them against the task: how recent, how trusted, how often contradicted, and whether they apply to what this task touches.
2. **Treat the prompt as a list you design.** Remove repeats, choose the order, and put what matters most at the start or the end. Then check whether the order changed anything.
3. **Push, or require.** Put the key facts in before the first turn, or make a lookup mandatory before the first step that can't be undone.
4. **Log what you showed, and where.** Now and then swap two positions or add an extra item. Otherwise your logs only tell you about your own past choices.
5. **Borrow the testing habits before the models.** Compare whole tasks, hold some back, and report cost and speed next to quality.

## What this does not prove

This is an argument, not an experimental result. The test that matters would compare a ranker that knows the task with a strong reranker and with plain search, on whether whole tasks succeed. I haven't run it. Until someone does, the claim that ranking is the missing step is an informed bet.

The opening story is one task on one model. In later work, agents called a knowledge tool in 37 of 43 tasks when it was live and prominent in their workspace. Pushing had its own failure. Where we attached a frozen copy of the knowledge instead, the agents never called the live source, and in 12 of 17 tasks they read the stale copy. Pushing wins attention, but not always for the right version.

The comparison also flatters my own background. I spent seven years on recommenders, taking one from a million users to two hundred million, before moving to code search and now to knowledge for agents. Someone with that history would see recommendation everywhere. Discount accordingly.

But the failure I opened with is real: a knowledge system that was well built, well described and never used. An agent that doesn't sense a gap can't ask about it. Recommenders start from there, and decide what to show without waiting to be asked.
