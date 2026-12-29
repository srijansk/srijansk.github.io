---
title: "Retrieval Is Not Delivery"
publication: "Srijan Saket"
date: 2026-08-02
teaser: "An agent can find the right evidence and still lose the detail that matters before the final answer. Measuring the whole path instead of the last step."
dek: "An agent can find the right evidence and still lose the detail that matters before the final answer. So we kept scoring the answer and started measuring the path to it."
excerpt: "At baseline, the research agent in a two-agent question-answering workflow passed its writer only 22% of the expected excerpts it had actually read. The biggest leak was the handoff. Over a baseline and eight revisions on 45 fixed questions, here is what it took to measure the whole path instead of the last step, and what a structured handoff recovered."
coauthors: ["Susnato Dhar"]
tags: [retrieval, agents, evaluation]
series: "Evidence-carrying systems"
seriesOrder: 1
thumbnail: "/writing/retrieval-is-not-delivery/plate.svg"
cover: "/writing/retrieval-is-not-delivery/figures/evidence-record.svg"
socialImage: "/writing/retrieval-is-not-delivery/card.png"
featured: true
draft: false
---

The trace looked successful. A research agent opened the right internal document and found that retry events had to be excluded before a daily metric was computed. Its summary said only: *aggregate eligible records by day.* The final answer sounded plausible. It had dropped the one condition that changed the number.

This is an easy failure to misdiagnose. The search worked. The model read the evidence. Nothing crashed, nothing threw, no tool returned an error. If you only score the final answer, the obvious response is to tune retrieval again, or swap in a stronger model.

The traces showed something else. The system had found the answer and then compressed away the detail that made it useful. Retrieval succeeded. Delivery failed.

<div class="claim">In an agent system, evidence is only useful if it survives every boundary between the source and the answer.</div>

That example is illustrative, with details changed, but the pattern came from real traces. Susnato Dhar and I found it while working on a two-stage question-answering workflow. One agent searched engineering documentation, a set of indexed document collections, and live data. A second agent used the returned evidence to write the answer. We tested a baseline and eight revisions of that workflow against the same 45 questions, usually one run per question per version, and inspected, by hand, where the expected evidence disappeared.

## An answer has a supply chain

A production agent rarely goes straight from a source to an answer. It searches, opens documents, takes notes, hands work to another agent, and finally writes. Something can get lost at every step.

So asking whether the right document was found isn't enough. We asked whether the exact evidence the answer needed made it all the way, and measured that at each step.

<figure class="wide">
  <iframe src="/writing/retrieval-is-not-delivery/figures/evidence-path.html" title="Interactive: five steps from a source to an answer, each with its before and after number and what a failure there means" loading="lazy" class="fig-evidence-path"></iframe>
  <figcaption><b>Figure 1</b> — The biggest leak was step 3, passing the evidence on. Blue steps got better, and the orange one got worse. We didn’t score step 5.</figcaption>
</figure>

<div class="metric-grid">
  <div><span class="metric-value">22% &rarr; 60%</span><span class="metric-label">of the evidence the first agent had read reached the writer intact</span><span class="metric-context">45 questions, first version against last</span></div>
</div>

These numbers look low because the test is strict. It asks how much of the expected evidence survives, not whether the answer sounds reasonable. They describe the research agent's work, up to the message it handed over. We didn't score the writer's own answers.

<p class="takeaway"><b>Takeaway</b> Measure every step between the source and the answer. A score for the final answer tells you that something broke, and not where.</p>

## Failure 1: summaries lose the detail that matters

The first version asked the research agent for a short summary to pass to the writer. Short sounded efficient. It was compression at exactly the point where detail mattered most.

A source might say that a rule applies only to eligible records, per day, after leaving out retries. A fluent summary says *aggregate eligible records*. The gist survives and the conditions don't. The next agent can't tell, because a summary with something missing looks just like a complete one.

<figure class="wide">
  <a class="fig-zoom" href="/writing/zoom.html?f=/writing/retrieval-is-not-delivery/figures/evidence-record.svg"><picture><source media="(max-width: 700px)" srcset="/writing/retrieval-is-not-delivery/figures/evidence-record-m.svg" width="400" height="736" /><img src="/writing/retrieval-is-not-delivery/figures/evidence-record.svg" alt="Side-by-side comparison: a free-form summary preserving only the gist, versus a structured evidence record preserving verbatim excerpt, source, conditions, interpretation, and open gaps." width="1000" height="520" loading="lazy" decoding="async" /></picture></a>
  <figcaption><b>Figure 2</b> — Both start from the same sentence. The summary loses the retry rule, and nothing tells the next agent that it’s gone. The evidence record keeps it.</figcaption>
</figure>

We replaced the summary with a structured evidence record. The message had to carry the finding, the exact words, the source, the conditions, and anything still unresolved, each in its own field. The writer could now tell what the source said from what the research agent made of it.

At first, 22% of the relevant excerpts the agent had read reached its message intact. After the structured record, and the changes around it, 60% did.

<p class="takeaway"><b>Takeaway</b> Pass on the exact words, the source and the conditions, each in its own field.</p>

<details class="more">
<summary>How we scored this</summary>

Before any of the improvement work, reviewers wrote a reference answer for each question and tagged its hard requirements. An LLM judge then broke each answer into the facts it needed and located supporting passages in the corpus, and we spot-checked its output by hand. Recall is strict: if a question needed four facts and only two reached a given checkpoint (a measurement point along the path, not a saved state), recall there was 50%. At the reading checkpoint we counted facts; at the handoff we counted the supporting excerpts behind them. The two units can diverge either way: at baseline a fact often survived as gist while its supporting detail did not.

The handoff figures were averaged over repeated judging passes, because automated evaluators drift between passes (the fact-level 36% → 46% below comes from a single pass). Repeated passes measure the judge, though, not the run: each version ran once per question. [Your Eval Has a Noise Floor](/writing/your-eval-has-a-noise-floor/), the third post in this series, measures both kinds of movement on a different benchmark.

Counted end to end, across all the expected excerpts whether read or not, the share that reached the writer rose from 23% to 52%. Counted by facts instead of excerpts, it rose from 36% to 46%. In one judging pass at baseline, about half of what arrived had lost a qualifier or a detail.

<p class="metric-note">Fixed 45-question internal evaluation, reference-document evidence. The 22% to 60% and the 23% to 52% describe the same research-to-writer message with different denominators, so they do not chain; the second also credits the few excerpts that reached the handoff without a full read, and averages per question, so at baseline it sits slightly above the first. Baseline versus final version; changes were cumulative.</p>

</details>

## Failure 2: the agent stopped reading too soon

Our internal knowledge was one long reference document: an overview, operating rules, metric definitions, a glossary. The evidence for a single question was often spread over several of those sections. The agent would read one that looked right, and stop.

Putting the whole document into the prompt was one option. We didn't test it, and the research gives little reason to expect it to help: models [use the middle of a long input less well](https://arxiv.org/abs/2307.03172).

Instead, we gave the agent a map of the document. Before finishing, it checked which sections it hadn't read, and followed each important term from section to section. Over those revisions, the share of expected facts it fully found rose from 69% to 82%. Several had been missed every time before, sitting in the glossary.

## Failure 3: it kept trying sources that were empty

The agent could search several document collections, but not every team had every collection. We showed it the full list anyway. It spent real turns on sources that couldn't return anything, and then had to decide what an empty result meant.

In the logs this looked like poor search. It was a poor menu. **A tool that can't work shouldn't be competing for the agent's attention.**

We worked out what was searchable for each team before the agent started, and hid the rest. Attempts to search unavailable sources fell from 75 to 0. So did the one search in seven that had been coming back empty.

## Failure 4: the document was out of date

A well-cited answer can still be wrong, because documents describe what was intended and live systems show what is true now.

So we made checking the live system its own step. In the final version, 14 of the 45 questions set off a check, mostly those about numbers or anything that changes. One check found that the field needed to join two tables didn't exist. Another found that a table the documentation relied on had stopped receiving data. In both cases the right answer was to say so.

<p class="takeaway"><b>Takeaway</b> Give the agent a map of what it hasn't read, hide what doesn't work, and check anything that can change.</p>

## What got worse

Following each fact step by step also stopped us from declaring victory early. The rate at which search returned the exact document we expected fell from 40% to 14%. The agent got better at using the reference document, while search in the other collections got worse. Little evidence from those collections ever reached the writer: about 6% at first and 10% at the end. We never fixed that.

So pair every improvement with a measure of what it might damage. A single overall number would have hidden this one.

## A checklist for agent builders

1. **Track each fact from source to answer.** Record what the agent opened, what it took from it, what it passed on and what it checked.
2. **Structure the messages between agents.** Keep exact words, interpretation, source, conditions and open questions in separate fields.
3. **Load what's needed now.** Keep pointers to the rest, and record what hasn't been read.
4. **Show the agent only tools that work.**
5. **Use the most direct source.** Documents are good for rules and background. Live systems are better for current fields and counts.
6. **Allow honest gaps.** *The sources disagree* and *these tables can't be joined* are good answers. A system that must always answer will eventually invent one.
7. **Track what got worse**, along with cost and speed.

## What this does not prove

This was one internal system, tested on 45 questions drawn from five tasks. Each version ran once per question, so by the standard of [a later post in this series](/writing/your-eval-has-a-noise-floor/), these are single-run comparisons. The gain in passing evidence on is large next to the noise measured there, on a different benchmark. The gain in reading is smaller, and provisional.

The changes also piled up, and we didn't test them one at a time. So each before-and-after compares the first version with the last. It isn't the effect of the one fix described beside it. An AI judge built the list of expected evidence from answers written by people, and we checked only samples of it by hand. We didn't track cost, though item 7 tells you to.

What I'd defend is narrower: **a final-answer score can't see where the evidence got lost.** Better search can't bring back a fact that was cut three steps later. In the example I opened with, the retry rule had been found and read, and then left out of a one-line summary.

<details class="more">
<summary>Related work</summary>

None of this is new in kind. Anthropic's account of its [multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system) routes subagent output to a filesystem to minimise a game of telephone between stages, and Cognition [argues](https://cognition.com/blog/dont-build-multi-agents) for sharing full agent traces rather than individual messages. [RAGAS](https://arxiv.org/abs/2309.15217) and [ARES](https://arxiv.org/abs/2311.09476) already score retrieval separately from generation. The [MAST failure taxonomy](https://arxiv.org/abs/2503.13657) groups multi-agent failures into system design issues, inter-agent misalignment and task verification, and argues that failure is *"not merely a function of challenges in the underlying model."* And Anthropic's [context-engineering guide](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) recommends that sub-agents return *"a condensed, distilled summary"* of their work, which is the compression this post is about. What has been missing is a measurement of what that compression costs, and of what a structured record recovers.

</details>
