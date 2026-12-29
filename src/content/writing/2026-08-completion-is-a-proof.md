---
title: "Completion Is a Proof, Not a Status"
publication: "Srijan Saket"
date: 2026-08-22
teaser: "A coding agent is not finished when its stream closes. It is finished when its processes are dead, its output is drained, and its workspace is durable, and the runtime can show evidence for all three."
dek: "A coding agent is not finished when its stream closes. It is finished when its processes are dead, its output is drained, and the workspace it changed is durable, and the runtime can show evidence for all three."
excerpt: "A command in a remote sandbox wrote one unbroken 4 MiB line. The HTTP stream returned no output and no terminal event, the producer was still alive blocked on its pipe, and the request had already discarded the handle used to cancel it. To the caller the tool call was over. To the machine the computation had not ended. Four independent clocks settle at the end of an agent run, and many platforms compress all four into a single status field."
coauthors: ["Vivek Sharma"]
tags: [agents, systems, reliability]
series: "Evidence-carrying systems"
seriesOrder: 2
thumbnail: "/writing/completion-is-a-proof/plate.svg"
cover: "/writing/completion-is-a-proof/figures/four-clocks.svg"
socialImage: "/writing/completion-is-a-proof/card.png"
featured: true
draft: false
---

A command in a remote coding-agent sandbox wrote one unbroken 4 MiB line. The HTTP stream returned no output and no terminal event. The producer was still alive, blocked on its pipe, and the request had already cleaned up the ordinary handle used to cancel it.

To the caller, the tool call was over. To the machine, the computation had not ended.

Retrying at that moment could run the same logical command twice. Releasing the sandbox could discard files it had changed. Showing a green *done* badge would convert real uncertainty into a stated fact.

<div class="claim">A closed connection is evidence about transport. It is not evidence about the process, its output, or the durability of its effects.</div>

This class of bug matters because coding agents do more than call short APIs. They compile projects, run test suites, install packages, start servers, and write artifacts. Each action crosses several systems that fail independently: the model, the workflow, the HTTP request, the process owner, the log store, and the workspace store.

What follows is the contract <b>Vivek Sharma</b> and I arrived at, the tests we ran on it, and the parts we still cannot prove.

## One status hides four clocks

Many agent products squeeze the end of a run into one word: running, succeeded, failed, lost. At least four things finish separately.

1. **Connection** (transport): did the request or stream return?
2. **Process**: can the command, or anything it started, still run?
3. **Output**: has everything it printed been read, down to the last byte?
4. **Files** (workspace): are the changed files saved in a snapshot you have checked and could restore?

They can finish in any order. A request can vanish while the command carries on. A command can exit while something it started is still printing. And the model can say it's done at any point. That tells you it wants to stop, not that stopping is safe.

<figure class="wide">
  <!-- Inlined from figures/four-clocks.svg (canonical; edit there, then re-inline).
       Inline rather than <img> so the page's print and reduced-motion rules apply:
       an <img> sub-document would print at frame zero, i.e. empty. -->
  <a class="fig-zoom" href="/writing/zoom.html?f=/writing/completion-is-a-proof/figures/four-clocks.svg">
  <svg xmlns="http://www.w3.org/2000/svg" id="fc" class="fig-desk" viewBox="0 0 1000 420" width="1000" height="420" role="img"
       aria-labelledby="title desc" font-family="Inter, system-ui, -apple-system, 'Segoe UI', sans-serif">
    <title id="title">Four clocks settling independently at the end of an agent run</title>
    <desc id="desc">Four horizontal lanes — transport, process, output, workspace — each settling at a different point on the same timeline. In this run, transport settles first. The span between the transport settle and the workspace settle is marked as the window in which a run looks finished but is not, where duplicate execution and lost files occur. Safe completion is only at the last settle.</desc>
    <style>
      #fc .lane-label { font-size: 14.1px; fill: #111113; font-weight: 600; }
      #fc .lane-sub { font-size: 11.75px; fill: #62646C; }
      #fc .kicker { font-size: 11.75px; fill: #62646C; letter-spacing: .11em; text-transform: uppercase; }
      #fc .tick { font-size: 11.75px; fill: #62646C; }
      #fc .flag { font-size: 14.1px; fill: #2443D6; font-weight: 600; }
      #fc .danger { font-size: 12.9px; fill: #C2410C; font-weight: 600; }
      #fc .danger-sub { font-size: 12.9px; fill: #C2410C; }
      #fc .bar { fill: #2443D6; opacity: .82; }
      #fc .bar { animation: grow .85s cubic-bezier(.4,0,.2,1) both; }
      #fc .late { animation: fade .45s ease-out both; }
      @keyframes grow { from { width: 0; } }
      @keyframes fade { from { opacity: 0; } }
      #fc #b1 { animation-delay: .15s } #fc #d1 { animation-delay: 1.00s }
      #fc #b2 { animation-delay: .75s } #fc #d2 { animation-delay: 1.60s }
      #fc #b3 { animation-delay: 1.35s } #fc #d3 { animation-delay: 2.20s }
      #fc #b4 { animation-delay: 1.95s } #fc #d4 { animation-delay: 2.80s }
      #fc #zone { animation-delay: 1.15s }
      #fc #safe { animation-delay: 2.90s }
      @media (prefers-reduced-motion: reduce), print {
        #fc .bar, #fc .late { animation: none; }
      }
    </style>
    <rect width="1000" height="420" fill="#FFFFFF"/>
    <text class="kicker" x="30" y="28">One run · four independent clocks</text>
    <g class="late" id="zone">
      <rect x="412" y="52" width="414" height="272" fill="rgba(194,65,12,0.07)"/>
      <line x1="412" y1="52" x2="412" y2="324" stroke="#C2410C" stroke-width="1.25" stroke-dasharray="3 3" opacity=".65"/>
      <text class="danger" x="424" y="348">The window where a run looks finished and is not</text>
      <text class="danger-sub" x="424" y="366">Retry here duplicates work. Release here discards files.</text>
    </g>
    <g>
      <text class="lane-label" x="30" y="82">Connection</text>
      <text class="lane-sub"   x="30" y="98">did the stream return?</text>
      <rect x="190" y="68" width="740" height="22" rx="2" fill="#F4F4F5" stroke="#EBEBEE"/>
      <rect id="b1" class="bar" x="190" y="68" width="222" height="22" rx="2"/>
      <circle class="late" id="d1" cx="412" cy="79" r="5" fill="#2443D6"/>
      <text class="lane-label" x="30" y="147">Process</text>
      <text class="lane-sub"   x="30" y="163">can it still run?</text>
      <rect x="190" y="133" width="740" height="22" rx="2" fill="#F4F4F5" stroke="#EBEBEE"/>
      <rect id="b2" class="bar" x="190" y="133" width="385" height="22" rx="2"/>
      <circle class="late" id="d2" cx="575" cy="144" r="5" fill="#2443D6"/>
      <text class="lane-label" x="30" y="212">Output</text>
      <text class="lane-sub"   x="30" y="228">read to the last byte?</text>
      <rect x="190" y="198" width="740" height="22" rx="2" fill="#F4F4F5" stroke="#EBEBEE"/>
      <rect id="b3" class="bar" x="190" y="198" width="488" height="22" rx="2"/>
      <circle class="late" id="d3" cx="678" cy="209" r="5" fill="#2443D6"/>
      <text class="lane-label" x="30" y="277">Files</text>
      <text class="lane-sub"   x="30" y="293">saved and checked?</text>
      <rect x="190" y="263" width="740" height="22" rx="2" fill="#F4F4F5" stroke="#EBEBEE"/>
      <rect id="b4" class="bar" x="190" y="263" width="636" height="22" rx="2"/>
      <circle class="late" id="d4" cx="826" cy="274" r="5" fill="#2443D6"/>
    </g>
    <g class="late" id="safe">
      <line x1="826" y1="52" x2="826" y2="324" stroke="#2443D6" stroke-width="1.25"/>
      <polygon points="826,46 820,56 832,56" fill="#2443D6"/>
      <text class="flag" x="826" y="38" text-anchor="middle">safe to finish</text>
    </g>
    <line x1="190" y1="324" x2="930" y2="324" stroke="#DCDCE0"/>
    <text class="tick" x="190" y="342">model says it is done</text>
    <text class="tick" x="930" y="342" text-anchor="end">everything checked</text>
    <line x1="30" y1="386" x2="970" y2="386" stroke="#EBEBEE"/>
    <text class="lane-sub" x="30" y="404">A status field can record only one of these.</text>
  </svg>
  <img class="fig-phone" src="/writing/completion-is-a-proof/figures/four-clocks-m.svg" alt="Four things that finish at different times: the connection first, then the process, its output, and the saved files. Between the first and the last, the run looks finished and is not." width="400" height="452" loading="lazy" decoding="async" />
  </a>
  <figcaption><b>Figure 1</b> — In the shaded part, the run looks finished and isn’t. This is one possible order, with the connection closing first. Whatever the order, it’s safe to finish only after the last bar ends.</figcaption>
</figure>

## Replace the status with receipts

Our answer is to ask each part of the system for a receipt, covering only what it can see for itself.

- The **session runtime** runs the commands. Its receipt says that nothing it started is still running, where the output ends, and the last file change it made.
- The **workspace service** saves the files. Its receipt says which changes were saved (the *watermark*), which snapshot holds them (the *manifest*), and which run was allowed to write it (the *generation*).
- The **close step** stops new work, waits for every session to finish, and checks that the snapshot covers their last changes. Only then does it report success and release the machine.

<figure class="wide">
  <a class="fig-zoom" href="/writing/zoom.html?f=/writing/completion-is-a-proof/figures/completion-authorities.svg"><picture><source media="(max-width: 700px)" srcset="/writing/completion-is-a-proof/figures/completion-authorities-m.svg" width="400" height="612" /><img src="/writing/completion-is-a-proof/figures/completion-authorities.svg" alt="Diagram showing three authorities (session runtime, workspace service, close protocol), each certifying only facts it can observe, joined into a single completion decision." width="1000" height="500" loading="lazy" decoding="async" /></picture></a>
  <figcaption><b>Figure 2</b> — Follow the two receipts down. Each part vouches only for what it can see, and success is reported only once both receipts are in.</figcaption>
</figure>

Now "finished" is something you work out from saved facts, and not a word that someone writes into a field. If the process receipt is there and the file receipt isn't, you know what you're waiting for and who owes it. You can also try the last step again without running the command twice.

<p class="takeaway"><b>Takeaway</b> Don't ask one component whether the run is done. Ask each one for the part it can prove.</p>

## Five rules for agent runtimes

### 1. A command needs a name that outlives the connection

Give each command a key that never changes, along with a fingerprint of what it was asked to do. If the same request arrives again, return the session that's already running instead of starting a second one. An HTTP request ID won't do, because it can disappear while the process lives on.

### 2. Keep output as bytes, not lines

Tools that read line by line either cap the length of a line or keep buffering without limit, and output isn't always text. Read it in fixed-size chunks into a log that only grows. Then a new reader can pick up where the last one stopped. Decode and shorten it later.

### 3. The model doesn't supervise the process

Timeouts, stopping a command and collecting its output must all keep working when nobody is watching. If the model has to keep asking whether a command is done, safety depends on it remembering to ask. The model decides *what* to run. The runtime owns *how it ends*.

### 4. "Unknown" is a real state

If the program that owned a process disappears, a missing record doesn't prove that the process died. Stop accepting new work, and go and find out, or destroy the whole sandbox. Until you have proof, don't start it again and don't guess an outcome.

The proof has to come from a boundary you can see is empty, such as a container with no live processes or a destroyed sandbox. Stopping a process group wasn't enough in our tests. A child process that had started its own session survived, and kept the output open.

### 5. Closing means checking everything together

When the model says it's done, treat that as pending. Then, in this order:

- let no new work start, and finish or stop every session
- scan the files one last time, to catch changes nobody reported
- save the snapshot last, and read that exact version back
- block this run from writing again

Only then report the result and release the machine. As a formula:

```text
complete(task) =
  admission_is_sealed
  AND every_session_has(death_proof, final_output_cursor, terminal_mutation)
  AND checkpoint_covers(final_scan_boundary)   -- >= every terminal_mutation
  AND checkpoint_manifest_reads_back_exactly
  AND checkpoint_carries_runtime_fence
```

## What we saw when we tested it

We took the model out and ran a set of commands on one live sandbox, first through the old streaming path and then through the new one. These are single observations, not success rates, and they cover rules 1 to 3.

- **Sending the same command twice.** Before, it ran twice. After, it ran once, and the second request got the same process back.
- **One line of 4 MiB.** Before, no output and no end signal arrived, and the command was still stuck. After, all 4,194,304 bytes came back in order.
- **A silent command with a time limit.** Before, a command with a 1-second limit ran for 4.2 seconds and was reported as a success. After, one with a 1.5-second limit was stopped, even though it ignored the first request to quit.
- **Output that isn't text.** Before, a 256-byte test came back empty. After, a 1,024-byte test came back identical.
- **The reader disconnects.** Before, the command kept running and there was no way to reconnect. After, sixteen 20-second sessions ran with nobody reading, and all their output could be replayed.

**The long line** wasn't ordinary truncation. The reader had a 64 KiB limit per line and failed. The command then filled its pipe and got stuck, and the cleanup threw away the handle we needed to stop it. Those were two bugs with one symptom.

**The time limit** failed for the opposite reason. The clock was checked only when output arrived. A silent command never triggered the check, and silence is exactly what a time limit is for.

We tested rule 4 separately. We killed the owner of a session along with its child. The runtime noticed, destroyed the sandbox, recorded that as proof, and only then closed the session. Rule 5 has passed tests against a real database, but we haven't yet broken it on purpose at every step.

<p class="takeaway"><b>Takeaway</b> Test the endings. A long line, a silent command and a lost connection each broke the old path in a different way.</p>

## A review checklist for any agent platform

You don't need our design to use this. Ask the team that runs any long-running agent:

- If a tool call is retried, what stops the command from running twice?
- Who owns the process once the request or the worker is gone?
- Can a new reader pick up the output where the last one stopped?
- What proves that nothing the command started is still running?
- Which file change must the final snapshot include, and does anyone read it back?
- When the outcome is unknown, do you hold off, or call it a failure?
- Which receipt allowed the platform to show success?

If the answers come down to *the stream ended*, *the exit code was zero*, or *the model said it was done*, the platform has a status. It doesn't yet have proof.

## What this does not prove

The receipts are only as good as what they rest on. We assume that the store holding them isn't corrupt, that reading back an exact version of a file can be trusted, and that the sandbox provider either reports a process's state correctly or can confirm that the sandbox was destroyed. This isn't formal verification.

It also doesn't promise that a command runs exactly once. After we have proof that a process died, a retry may run it again on top of whatever the first attempt left behind. If a sandbox can be neither inspected nor destroyed, the close step can stay blocked. That's what we intended, and it's still an outage. Output lost before it was saved anywhere can't be recovered. And anything the run changed outside its own files, such as an API call, a database write or an email, needs its own way to be undone.

The evidence is narrower than a finished benchmark. The tests above are our own records and not a public dataset. We haven't yet qualified it under heavy parallel load, several recovery paths for specific providers are unmeasured, and we haven't published how long it takes from a process ending to a verified success.

Recent work comes close to this. [Agent libOS](https://arxiv.org/abs/2606.03895v3) goes furthest: it marks each outside effect as committed, failed or unknown, and never treats a timeout as proof that nothing happened. As far as we found, no other work checks the process, the output and the files together before calling a run finished.

<details class="more">
<summary>Where the ideas come from</summary>

None of the parts is new. The thesis is the [end-to-end argument](https://web.mit.edu/Saltzer/www/publications/endtoend/endtoend.pdf): in Saltzer, Reed and Clark's careful file transfer, the transfer is declared committed only after the receiver reads the file back from disk and the checksums match. The rules are settled practice: idempotency keys, cursor-based log replay, systemd's TERM-then-KILL across a control group, Kubernetes' Unknown pod phase and at-most-one StatefulSets, and durable execution, which Vivek Chandela and I have [written about before](https://bitsnneurons.substack.com/p/crash-proof-custom-agents). What is easy to skip in an agent runtime is the join at the end of a run.

Beyond Agent libOS, [Crab](https://arxiv.org/abs/2604.28138) and [AgentRewind](https://arxiv.org/abs/2608.14380) coordinate recovery with the state of the environment, and [Cordon](https://arxiv.org/abs/2606.17573) holds tool effects back behind a transaction.

</details>
