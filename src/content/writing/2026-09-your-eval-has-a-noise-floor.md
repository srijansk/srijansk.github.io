---
title: "Your Eval Has a Noise Floor"
publication: "Srijan Saket"
date: 2026-09-05
teaser: "Before you can tell whether a change helped, you have to know how much your benchmark moves when nothing changes at all. Usually nobody has measured that."
dek: "Before you can say a change helped, you need to know how far your benchmark moves when nothing changes at all. Almost nobody measures that first, and it is cheap next to what it saves you."
excerpt: "One configuration, run four times with nothing changed, scored 33, 27, 17 and 25 claims out of sixty. Re-judging a byte-identical artifact under the same protocol moved its score by four. On that benchmark, one run against one run told us nothing unless the gap was about 18 claims. Here is how to find your own floor, what it costs, and why scoring the same output again will not save you."
tags: [evaluation, benchmarks, agents]
series: "Evidence-carrying systems"
seriesOrder: 3
thumbnail: "/writing/your-eval-has-a-noise-floor/plate.svg"
cover: "/writing/your-eval-has-a-noise-floor/figures/claim-decomposition.svg"
socialImage: "/writing/your-eval-has-a-noise-floor/card.png"
featured: true
draft: false
---

A configuration scored 33 claims out of sixty. I ran it again, unchanged: 27. Twice more: 17 and 25.

The code, corpus, prompt, model and reasoning effort were all the same. The only difference was that I had run it again. Sixteen claims separated the best run from the worst, on a benchmark where people were reporting three-claim improvements to me as wins.

<div class="claim">If a change moves the score less than an unchanged re-run does, a single run cannot tell you the change did anything.</div>

That sounds obvious, and it's easy to ignore. Checking costs real money and gives you no new feature. It's the experiment that tells you your other experiments were wrong, so nobody is excited to run it.

This post covers what I measured, what it cost, and the steps I'd now insist on before believing that one version of an agent beats another. The benchmark asks an agent to write a long technical document, and an AI judge checks it for 60 claims. I built the benchmark, and my team built the system and the judge, so read my numbers with that in mind.

## Two things move your score

**The judge.** Give it the same document twice and it may score it differently. To measure this, freeze one output and score it again.

**The run.** Give the agent the same task twice and it writes a different document. To measure this, run the same version again and score both outputs in the same way.

People mix these up, and it's expensive. If you blame the agent for the judge's noise, you'll tune settings that were never the problem. If you blame the judge for the agent's noise, you'll pay for more scoring that can't help.

<div class="metric-grid">
  <div><span class="metric-value">4 of 60</span><span class="metric-label">same document, scored twice</span><span class="metric-context">the largest gap in three checks</span></div>
  <div><span class="metric-value">6.4 of 60</span><span class="metric-label">same version, run again</span><span class="metric-context">typical spread between runs (standard deviation)</span></div>
  <div><span class="metric-value">18 of 60</span><span class="metric-label">gap you need with one run each</span><span class="metric-context">before it’s probably real</span></div>
</div>

On my benchmark the run mattered far more. The judge accounted for roughly a tenth to a sixth of the variance between runs. So scoring the same output more times can't rescue a small gap. Only more runs can.

A spread of 6.4 is the typical size of the noise. The gap between two single runs is noisier still, because both of them move. On this benchmark that gap had to pass about 18 claims to mean anything. A lot of the differences people were reporting to me were under six.

<figure class="wide">
  <iframe src="/writing/your-eval-has-a-noise-floor/figures/noise-floor.html" title="Interactive chart: an observed difference between two configurations compared against the 95% noise band for one, three or ten runs per configuration" loading="lazy" class="fig-noise-floor"></iframe>
  <figcaption><b>Figure 1</b> — Drag the slider past the orange band and the gap is probably real. With more runs the band shrinks, so smaller gaps start to count. It’s worked out from the spread I measured: 6.4 claims, on a 60-claim benchmark.</figcaption>
</figure>

<p class="takeaway"><b>Takeaway</b> Run the same version again before you compare it with anything. If you can afford only one extra thing, make it another run and not another scoring pass.</p>

## What it costs

Say you compare two versions, run each three times, and score each output five times. That's six documents and thirty scoring passes, to make one honest claim about one change. On expensive models that can be most of your budget.

Three runs is also a minimum. On my numbers, it reliably finds only gaps of about 15 claims. Finding a 6-claim gap would take about 18 runs of each version.

There are three ways to afford it, and I like them in this order.

**Test fewer things.** Two changes tested properly are worth more than six numbers you can't defend.

**Measure the judge once.** Its share of the noise is small, so one estimate can cover everything you score the same way. Measure it on good, middling and bad outputs, because judges change their minds most on claims that are half met. Do it again whenever the scoring guide or the judge model changes.

**Write down what you expect before you run.** It's free. It doesn't shrink the noise, but it stops you from picking the comparison after you've seen it. Keep a list of every run, including the ones that went against you.

<p class="takeaway"><b>Takeaway</b> Three runs of each version is where honest comparison starts. If you can't afford that, test fewer changes.</p>

## Why the judge changes its mind

Take a claim like *the nightly job excludes retried events before aggregating, and this changed in the second era of the pipeline*. It's really three or four claims in one. A document that gets the exclusion right and the era wrong scores the same as one that gets neither. A judge asked whether that claim is "present" will sometimes round up.

When I looked at the document that lost four claims on a second scoring, all four had gone from correct to partial. The judge had been stricter about the same requirements. Across all three checks, the same few compound claims kept flipping.

<figure class="wide">
  <a class="fig-zoom" href="/writing/zoom.html?f=/writing/your-eval-has-a-noise-floor/figures/claim-decomposition.svg"><picture><source media="(max-width: 700px)" srcset="/writing/your-eval-has-a-noise-floor/figures/claim-decomposition-m.svg" width="400" height="580" /><img src="/writing/your-eval-has-a-noise-floor/figures/claim-decomposition.svg" alt="Diagram: one compound rubric claim decomposed into four atomic assertions, three of them met, scored three ways: whole claim 0%, fraction of assertions met 75%, all assertions required 0%." width="1000" height="440" loading="lazy" decoding="async" /></picture></a>
  <figcaption><b>Figure 2</b> — The same document earns 0% or 75%, depending on how you count. Scored whole, almost right looks the same as completely missing.</figcaption>
</figure>

Splitting each claim into single facts gives the judge a question it can answer. It also changes the score, although no system got better. In my case scores fell for 12 of 14 documents, by up to 8 claims, and I had changed the number of scoring passes at the same time. I haven't yet measured how much splitting shrinks the noise.

So **a score can be compared only with another score from the same version of the scoring guide.** Give the guide a version number, and publish what changed.

<p class="takeaway"><b>Takeaway</b> Ask the judge one question at a time, and never compare scores across versions of the guide.</p>

## Two numbers that look like progress

**More isn't better.** The number of facts a document states goes up with its length and formatting. If you optimise for it, you'll get more facts, and not a better document.

**Obeying isn't scoring.** I've watched a version pass eleven of twelve instruction checks and score no better than the one it was meant to improve. My working explanation is that attention is limited: add a requirement, and something else gets less of it.

## The steps

1. **Score a few frozen outputs again**, good and bad ones, several times each. That's your judge's noise.
2. **Split compound claims** into single facts, and say how you count them.
3. **Run each version at least three times**, and publish the spread as well as the average.
4. **Compare the gap with the band.** If the gap falls inside it, report it as "too close to call", not as a small win.
5. **Version the scoring guide**, and never compare across versions without saying so.
6. **Write down what you expect, and log every run**, especially the ones that went against you.

Most of this is dull, and all of it is cheaper than spending six months building on a three-claim improvement that was only luck.

<details class="more">
<summary>The same steps, with the statistics</summary>

1. **Measure judge variance first.** Re-score several frozen artifacts spanning your score range, several times each, and report per-claim agreement and the spread of the total. One re-score is one draw.
2. **Decompose compound claims** into atomic assertions, and say which ruler and which aggregation rule produced the number.
3. **Judge with several passes, take the majority, and state the tie rule.** Four verdict classes can tie at any count. Majority voting removes some of the judge's randomness and none of its bias, and it moves the expected score, so the number of passes belongs in the rubric version too.
4. **Repeat generation at n ≥ 3** on unchanged configurations, and publish the spread, not only the mean. A standard deviation from three runs is itself uncertain by a factor of several.
5. **Compare with an interval, not a threshold.** State your floor as a standard deviation, with its n. Report the difference in means with a 95% interval over runs (half-width about 2.8σ/√n: here about 18 claims at n = 1, 10 at n = 3, and 6 only at n ≈ 10). If the interval spans zero, report it as *inside the noise*, not as a small win. These assume σ comes from many earlier runs, your stated floor; if σ comes only from the runs being compared, use a t-multiplier, and at n = 3 the half-width is about 14.5.
6. **Version the rubric.** Ship the changelog. Never compare across versions silently.
7. **Check automatically for leaked answers**, over every string the model sees, against the whole answer key, and keep people who have read the key away from prompts and seeds.
8. **Pre-register expectations and log every run**, especially the ones that went against you.


Evan Miller's [Adding Error Bars to Evals](https://arxiv.org/abs/2411.00640) gives the formulas, and [Card et al.](https://arxiv.org/abs/2010.06595) showed how often comparisons in language research are too small to detect what they claim. What changes for long documents is the unit. One run is scored on every claim at once, so claims rise and fall together, and the thing to repeat is the run. Which claims made it into the guide is a third source of noise. At sixty claims, that alone is worth about four claims of standard error.

</details>

<details class="more">
<summary>If you build both the system and the benchmark</summary>

If you build both the system and the benchmark, the failure mode is not that you cheat. It is that you drift.

A phrase from the answer key finds its way into a prompt as a helpful example. A threshold from the gold set gets hardcoded as a sensible default. A seed query is written by someone who has read the claims. None of it feels like cheating and all of it inflates the score without improving anything real.

The defence I trust most is mechanical: a check that extracts every model-facing string (system prompts, tool descriptions, output contracts, injected directives, seed lists) and fails a required check before merge if any distinctive token from the answer key, such as an identifier, a flag name or a number, appears in it. It catches verbatim leaks, the common case. It cannot catch paraphrase. A seed query written by someone who has read the claims shares concepts, not tokens, and passes; ours once passed a list of seed queries that turned out to be the evaluation domain's own vocabulary, and a reviewer, not the check, caught it. For that class the defence is procedural: prompts and seeds written by people who have not read the gold, or derived by the system from the raw task description.

For the mechanical part, two properties matter. Discover the surface automatically (build the agent and walk everything it will send) rather than trusting a list someone must remember to update, and scan the whole gold set rather than a hand-maintained token list. The system gets taught method. It never gets shown answers.

State the conflict of interest plainly, too. If you designed the benchmark and ran every system on it, say so in the first paragraph of the results, not in a footnote. A reader who discovers it themselves will discount everything else.

</details>

## What this does not prove

These numbers come from one kind of benchmark, one judge model and one kind of output: long technical documents, scored on 60 claims. Yours will differ. If a script does your scoring, you lose the judge's noise and keep the noise between runs, which was most of it here.

The noise isn't even constant on my own data. From one configuration to the next, the spread ranged from about 1 to 11 claims. I measured a handful of versions over a few weeks, so measure it for the ones you're comparing.

What I'd defend is the order. **Measure the movement before you measure the improvement.** The next time someone shows you a three-claim win, ask what the score did when nothing changed.
