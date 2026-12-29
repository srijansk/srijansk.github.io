---
title: "Context Aging: What an Agent Forgets While It Is Still Running"
publication: "Srijan Saket"
date: 2026-09-14
teaser: "An agent can lose a fact it is still holding: read in its first minute, never truncated, missing from what it writes twenty minutes later. A working name for that, what we built against it, and a null result."
dek: "An agent can lose a fact it is still holding: read in its first minute, never truncated, missing from the section it drafts twenty minutes later. What we saw, what we built against it, and why the score still did not move."
excerpt: "An agent read a two-step rule in its first minute and drafted it, more than twenty minutes later, as one step. Nothing had been truncated. Susnato Dhar and I built a list the agent writes as it finds things, reads back before drafting, and is checked against in code before it may close a section. The check fired. The score did not move. This post covers what we built, what happened, and the experiment that would settle the rest."
tags: [agents, context-engineering, memory]
coauthors: ["Susnato Dhar"]
series: "Context as a ranking problem"
seriesOrder: 2
thumbnail: "/writing/context-aging/plate.svg"
cover: "/writing/context-aging/figures/four-variables.svg"
socialImage: "/writing/context-aging/card.png"
featured: true
draft: false
---

The agent opened the file in its first minute. The rule it needed had two steps: drop every candidate scoring below a cutoff, then keep the top five. More than twenty minutes and nearly four hundred tool calls later, it drafted the section that described that rule. The rule had become "keep the top five." Later in the run it rewrote the same section, and still did not open the file again.

The details are changed here, but the sequence is what the trace showed. Nothing had been cut. The file was still in the history the model was reading from, word for word. It had stopped shaping what the agent wrote.

<div class="claim">An agent can still be holding a fact that no longer changes what it writes. That gap is the failure this post is about.</div>

Susnato Dhar and I ran into this with an agent that writes long reference documents, in single conversations that run for hundreds of turns. We built something to stop it. The agent used it, our check caught missing facts, and the score didn't move. I think that result is as useful as the fix, so both are here.

## Why the obvious fixes don't fix it

**A bigger window.** The rule was already in the window. More room keeps more material in, and the research below suggests that more material makes early facts weaker.

**A better model.** I haven't replayed these runs on a stronger model, so I can't rule it out. But [Laban and colleagues](https://arxiv.org/abs/2505.06120) saw facts from the middle turns of a conversation get lost in all fifteen models they tested. It was more muted in the stronger ones.

**Better search.** Search had found the file. The loss came afterwards.

## Three known failures, and a fourth way to look

There are good names for three ways a context goes wrong. **How much:** models get [less reliable](https://www.trychroma.com/research/context-rot) as the window fills. **Where:** facts in the [middle](https://arxiv.org/abs/2307.03172) of a long input get used less. **What:** a [wrong or conflicting](https://www.dbreunig.com/2025/06/22/how-contexts-fail-and-how-to-fix-them.html) item gets picked up and repeated.

None of these quite describes our rule. It was correct, and it was there. What stood out was time: how many turns passed between seeing the fact and needing it. I call that **context aging**.

<figure class="wide">
  <a class="fig-zoom" href="/writing/zoom.html?f=/writing/context-aging/figures/four-variables.svg"><picture><source media="(max-width: 700px)" srcset="/writing/context-aging/figures/four-variables-m.svg" width="400" height="520" /><img src="/writing/context-aging/figures/four-variables.svg" alt="Four rows, each a strip of context cells. How much: every cell is used less reliably as the window fills. Where: cells are strong at both ends and faint in the middle. What: one cell is marked wrong. When: an early cell is bright, but its influence fades before the strip reaches the present." width="1000" height="490" loading="lazy" decoding="async" /></picture></a>
  <figcaption><b>Figure 1</b> — Each strip is the same context window, and darker means better used. The bottom row is this post’s subject: an early fact that is correct and still there, and fades anyway.</figcaption>
</figure>

It's a way of looking, and I can't show that it's a separate cause. Conversations get longer as they get older, and no published measurement I know of pulls the two apart. In the [closest one](https://arxiv.org/abs/2604.20911), models followed an early formatting rule 73% of the time at turn 5 and 33% at turn 16. The author puts that down to the number of tokens, not the number of turns.

I still find the name useful, because it points at something you can do. You can't make a long run short without losing the work. You can choose when a fact comes back.

<p class="takeaway"><b>Takeaway</b> Ask when the agent last saw a fact, as well as whether it has seen it.</p>

## What the traces showed

**The agent read first and wrote later.** In five runs we audited, it never read a file again after its first draft. In the run from the opening, it rewrote the section more than half an hour after it had last read that file.

**Reminders came too late.** A prompt to go back and open the relevant files fired ten times in one run, while the agent was drafting, and was followed zero times. In another run, we made it read before the first draft. It was told to read four files, and it read all four.

**It had nowhere to put a fact.** There were no notes and no saved findings. Whatever the agent saw either became a sentence at once or stayed in the conversation and aged.

Not everything that looks like forgetting is, though. One early pipeline repeated the same query 247 times in a row, because our own code kept resuming it after it had finished. Check the code around the model before you blame its memory.

<p class="takeaway"><b>Takeaway</b> A reminder during drafting was ignored. A requirement before drafting was obeyed.</p>

## What we built: a list of facts

We gave the agent a ledger, which is just a list of facts it writes down as it finds them. It has three parts.

**Write it down when you see it, with the value.** Each row holds the finding, where it came from, and the number, date or threshold that matters. For the rule in the opening, it would look roughly like this:

```text
finding    candidate selection has two steps, not one
value      keep score ≥ p60, then the top 5
source     selection.py, lines 40–58
noted_at   minute 1
status     not yet drafted
```

**Read it back before you write.** The agent goes through the ledger before drafting each section. Manus does something similar when its agent keeps rewriting a to-do file, to [recite its goals](https://manus.im/blog/Context-Engineering-for-AI-Agents-Lessons-from-Building-Manus) back into the end of the context.

**Check it in code.** When the agent tries to close a section, our code compares the ledger with the text. If a noted fact is missing, it refuses once and lists what's missing. The second attempt passes, so the agent can't get stuck.

The check is coarse. It looks for a distinctive number or name from each row, and a row with neither, like the one above, isn't checked at all. A stricter mode checks the value itself, and it's off by default.

<figure class="wide">
  <iframe src="/writing/context-aging/figures/run-replay.html" title="Interactive: a 40-turn run in which four facts fade. Switch the ledger on to see them read back before each section is written" loading="lazy" class="fig-run-replay"></iframe>
  <figcaption><b>Figure 2</b> — The three sections need 10 facts between them. Without the ledger, only 2 get into the draft. With it, all 10 do. This shows the idea and assumes the ledger works perfectly. The real result is next.</figcaption>
</figure>

The ledger lives in our code, outside the conversation. So it survives when the conversation is shortened, and it [survives a crash](/writing/completion-is-a-proof/).

## The check fired and the score didn't move

The ledger was Susnato's first implementation. My part was testing it and the changes that followed. We scored the documents on 60 claims they should contain.

The agent used the ledger heavily, and the check refused to close sections dozens of times. Yet the first two runs found no more of the 60 claims than before. The agent noted what our instructions emphasised and looked at less of everything else. It leaned on one kind of source, and left two kinds uncited altogether.

We then set a minimum for each kind of source. That fixed the lopsided reading, and the score still didn't move beyond the noise. A later version, with more checks and a bigger budget, passed 11 of 12 compliance checks across three runs. The average stayed inside the noise too.

My working explanation is that noting competes with exploring for attention. An agent told to write things down writes down what it's pointed at. The check can tell you a number reached the text. It can't tell you that the condition around it survived, or that it was the right number to look for.

We still owe the clean comparison: the ledger alone, against the same set-up without it, at least three times each. After [measuring how much our scores move by chance](/writing/your-eval-has-a-noise-floor/), I won't quote a gain before that exists.

<p class="takeaway"><b>Takeaway</b> The ledger changed what the agent did. We haven't shown that it made the document better.</p>

## Give facts somewhere to live

A long run eventually has to shorten its own history, and a summary loses detail in the same way. One rule makes this safe: drop only what is already saved somewhere else. That means deciding where facts live before you need the space.

<figure class="wide">
  <a class="fig-zoom" href="/writing/zoom.html?f=/writing/context-aging/figures/three-tiers.svg"><picture><source media="(max-width: 700px)" srcset="/writing/context-aging/figures/three-tiers-m.svg" width="400" height="626" /><img src="/writing/context-aging/figures/three-tiers.svg" alt="Three stacked boxes. Working context: what the model is reading now. Task memory: a durable list of facts with their sources. Long-term memory: the reference document and its index. Arrows between the top two: note a fact when it is seen, read it back before drafting, draft from it, and a check in code before a section closes." width="1000" height="735" loading="lazy" decoding="async" /></picture></a>
  <figcaption><b>Figure 3</b> — Follow the blue arrows. A fact goes down into the list when it’s seen, and comes back up just before it’s needed. The code checks that it arrived.</figcaption>
</figure>

Keep in the conversation only what the current step needs, plus anything that would make the step wrong if forgotten. Put everything else in the list, with its source.

One mistake we made is worth avoiding. To save tokens, a second read of the same file returned a note saying "you have read this". That assumes the first reading still counts, which is exactly what aging breaks. I'd now return the saved facts from that file with the note, and always let the agent open it again.

Once facts live in a list, something has to choose which ones to bring back. That's a ranking problem, and [the previous post](/writing/agent-context-is-a-recommendation-problem/) is about it.

## A checklist

We'd build this again, with the caveat that none of it has yet moved a score.

1. **Write facts down when they're seen**, with the value and the source.
2. **Draft from the list**, not from memory.
3. **Make the check a requirement, before the step.** Advice during drafting was ignored.
4. **Shorten the history only after saving.** Drop what is on the list, and keep what isn't.
5. **Let the agent read a file again** whenever it's about to write from it.
6. **Score the outcome as well as the compliance.** A check that is obeyed every time can leave the score where it was. Look for what the new work pushed out.

## What this does not prove

The numbers are our own: a handful of writing runs we traced by hand, and comparisons of two or three runs on one benchmark, all with one family of models.

Someone could separate age from length. Hold the number of tokens and the position fixed, and vary only the turns since the fact was seen. I haven't run that. I'd like someone to, and I'd be glad to be told that aging is only length with a clock on it.

The ledger isn't free. In one run, notes took about a third of the request budget. It can also make a mistake last longer, because a wrong fact on the list gets read back every time. And saved memory doesn't always beat a full transcript: in [one study](https://arxiv.org/abs/2603.04814), the full transcript recalled more on all three benchmarks. If your run fits in the window and ends before anything fades, keep the transcript.

<details class="more">
<summary>Related work</summary>

- **Length.** [Chroma's Context Rot](https://www.trychroma.com/research/context-rot) tested 18 models. In [NoLiMa](https://arxiv.org/abs/2502.05167), 11 of 13 models fell below half their short-context score by 32K tokens when the fact had to be inferred.
- **Long conversations.** [Laban and colleagues](https://arxiv.org/abs/2505.06120) found an average drop of 39% when a task arrives in pieces. By the eighth turn, summaries drew 20% of their citations from documents introduced in that turn, and 8% each from those introduced in turns two and three. They call it loss-in-middle-turns, and suggest that models rely too much on early assumptions.
- **Attention as a budget.** Anthropic's [guide to context engineering](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) treats attention as finite. Its advice on shortening a history is to choose carefully what to keep.
- **Shortening safely.** [ACE](https://arxiv.org/abs/2510.04618) names what goes wrong when a summary is rewritten again and again. A [2026 paper](https://arxiv.org/abs/2606.11213) drops only actions whose effects are already saved, and ran 89 tasks in one session across 80 million tokens with no measurable loss. Manus drops a web page's content and keeps its address.
- **Where facts live.** [MemGPT](https://arxiv.org/abs/2310.08560) moves facts between a small main context and an outside store. Anthropic's [research agent](https://www.anthropic.com/engineering/multi-agent-research-system) saves its plan before it starts. [Zep](https://arxiv.org/abs/2501.13956) records both when a fact was saved and when it was true. [RaMem](https://arxiv.org/abs/2606.22844) shows what happens when memories lose the conditions that made them true.
- **What to bring back.** [Generative Agents](https://arxiv.org/abs/2304.03442) scored each memory on recency, importance and relevance.
- **Memory against transcripts.** In [Mem0's own paper](https://arxiv.org/abs/2504.19413), the memory system scored 66.9 against 72.9 for the full transcript, and won on speed and tokens.

</details>
