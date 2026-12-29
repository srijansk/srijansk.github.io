#!/usr/bin/env python3
"""Draw the phone versions of the static essay figures, plus what-it-costs.

The desktop figures are drawn on a 1000-unit canvas, so on a phone their labels
shrink to about 4px. Each one here is redrawn on a 400-unit canvas and served
below 700px through <picture>. Run from the repository root:

    python3 scripts/essay-figures.py
"""
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / 'public' / 'writing'
INK, SOFT, MUTED, BLUE, WARN = '#111113', '#2C2D32', '#62646C', '#2443D6', '#B93A0A'
LINE, FILL, PALE = '#DCDCE0', '#F7F7F8', '#F3F5FE'
FONT = "Inter, system-ui, -apple-system, 'Segoe UI', sans-serif"


class Fig:
    def __init__(self, w, h, title, desc):
        self.w, self.h, self.title, self.desc, self.o = w, h, title, desc, []

    def rect(self, x, y, w, h, fill='#FFFFFF', stroke='none', sw=1, rx=4, extra=''):
        self.o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>')

    def text(self, x, y, s, size=15, fill=SOFT, weight=400, anchor='start', extra=''):
        self.o.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" font-weight="{weight}" text-anchor="{anchor}" {extra}>{escape(s)}</text>')

    def lines(self, x, y, rows, lead=20, **k):
        for i, s in enumerate(rows):
            self.text(x, y + i * lead, s, **k)
        return y + len(rows) * lead

    def line(self, x1, y1, x2, y2, stroke=LINE, sw=1.25, extra=''):
        self.o.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{stroke}" stroke-width="{sw}" {extra}/>')

    def arrow(self, x, y1, y2, stroke=BLUE):
        d = 1 if y2 > y1 else -1
        self.line(x, y1, x, y2 - 7 * d, stroke, 1.6)
        self.o.append(f'<path d="M{x} {y2} l-5 {-9*d} h10 z" fill="{stroke}"/>')

    def raw(self, s):
        self.o.append(s)

    def save(self, path):
        body = '\n'.join(self.o)
        (ROOT / path).write_text(
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" width="{self.w}" height="{self.h}" role="img" aria-labelledby="title desc" font-family="{FONT}">\n'
            f'<title id="title">{escape(self.title)}</title><desc id="desc">{escape(self.desc)}</desc>\n'
            f'<rect width="{self.w}" height="{self.h}" fill="#FFFFFF"/>\n{body}\n</svg>\n')
        print(path, self.w, self.h)


# ------------------------------------------------ correct-your-agent-once
ROWS = [('Just ask', 'The agent answers, and that’s it'),
        ('Read and correct', 'It says what it did, you reply once'),
        ('Same questions, later', 'Corrections on file, nobody replies')]
COLS = [('Wrong answers', 'per 100 questions', [11.2, 5.6, 4.0], ['11', '6', '4']),
        ('Your minutes', 'per 100 questions, estimated', [0, 27.5, 0], ['none', '22 to 33', 'none']),
        ('The agent’s tokens', 'just asking = 1', [1, 2.0, 0.9], ['1×', '2×', '0.9×'])]
DESC = 'Three ways of working, averaged over two models. ' + ' '.join(
    f'{c[0]}, {c[1]}: ' + ', '.join(f'{r[0].lower()} {v}' for r, v in zip(ROWS, c[3])) + '.' for c in COLS)

f = Fig(1000, 384, 'What each way of working costs', DESC)
f.rect(20, 288, 960, 82, PALE, rx=6)
for i, (a, b) in enumerate(ROWS):
    f.text(40, 124 + 92 * i + 12, a, 18, INK, 650); f.text(40, 124 + 92 * i + 35, b, 14.5)
for j, (h, s, v, lab) in enumerate(COLS):
    x = 340 + 222 * j
    f.text(x, 42, h, 18, INK, 650); f.text(x, 65, s, 14.5, MUTED)
    f.line(x, 96, x, 370, '#B9BBC3')
    for i, val in enumerate(v):
        y = 124 + 92 * i; w = 122 * val / max(v)
        if val:
            f.rect(x, y, w, 28, BLUE if i == 2 else '#A9ACB6', rx=2)
        f.text(x + w + 9, y + 21, lab[i], 18, INK, 650)
f.save('correct-your-agent-once/figures/what-it-costs.svg')

f = Fig(400, 660, 'What each way of working costs', DESC)
y = 30
for h, s, v, lab in COLS:
    f.text(16, y, h, 18, INK, 650); f.text(16, y + 21, s, 14.5, MUTED); y += 36
    for i, val in enumerate(v):
        if i == 2:
            f.rect(8, y - 2, 384, 50, PALE, rx=5)
        f.text(16, y + 15, ROWS[i][0], 15, INK, 600 if i == 2 else 400)
        w = 250 * val / max(v)
        if val:
            f.rect(16, y + 22, w, 18, BLUE if i == 2 else '#A9ACB6', rx=2)
        f.text(16 + (w + 8 if val else 0), y + 37, lab[i], 16, INK, 650)
        y += 52
    y += 22
f.save('correct-your-agent-once/figures/what-it-costs-m.svg')

# ------------------------------------------------ context-aging
f = Fig(400, 520, 'Four ways a context fails', 'Four rows of cells. How much: every cell is used less reliably as the window fills. Where: cells are strong at both ends and faint in the middle. What: one cell is wrong. When: an early cell is bright, but its influence fades before the present.')
def cells(y, style):
    f.rect(16, y, 368, 44, 'none', BLUE if style == 'when' else '#9A9BA1', 1.4)
    for i in range(12):
        x = 23 + i * 29.8
        if style == 'much': f.rect(x, y + 9, 26, 26, INK, rx=2, extra='opacity=".28"')
        if style == 'where': f.rect(x, y + 9, 26, 26, INK, rx=2, extra=f'opacity="{0.12 + 0.5 * abs(i - 5.5) / 5.5:.2f}"')
        if style == 'what':
            f.rect(x, y + 9, 26, 26, WARN if i == 4 else INK, rx=2, extra='' if i == 4 else 'opacity=".5"')
            if i == 4: f.raw(f'<path d="M{x+8} {y+17} l10 10 m0 -10 l-10 10" stroke="#fff" stroke-width="2.5" stroke-linecap="round"/>')
        if style == 'when':
            if i == 1: f.rect(x, y + 9, 26, 26, BLUE, rx=2)
            else:
                f.rect(x, y + 9, 26, 26, 'none', '#B9BBC3', 1.2, 2)
                if 1 < i < 8: f.line(x + 3, y + 22, x + 23, y + 22, BLUE, 6 - i * .5, f'stroke-linecap="round" opacity="{1 - (i - 2) * .17:.2f}"')
for k, (n, s, st) in enumerate([('How much', 'Everything is used less well as it fills up', 'much'), ('Where', 'The middle gets overlooked', 'where'), ('What', 'One wrong item gets reused', 'what'), ('When', 'An early fact, still there, stops counting', 'when')]):
    y = 26 + k * 124
    f.text(16, y, n, 17, BLUE if st == 'when' else INK, 650); f.text(16, y + 21, s, 15); cells(y + 32, st)
f.text(384, 26 + 372 + 94, 'now', 14, MUTED, anchor='end')
f.save('context-aging/figures/four-variables-m.svg')

f = Fig(400, 626, 'Three places a fact can live', 'Working context: what the model is reading now. Task memory: a durable list with sources. Long-term memory: the finished document. Facts are noted down when seen, read back before drafting, and checked by code before a section closes.')
def box(y, h, a, b, c, fill=FILL, st=LINE):
    f.rect(16, y, 368, h, fill, st, 1.4); f.text(32, y + 29, a, 17, INK, 650); f.lines(32, y + 52, b, size=15); f.text(32, y + 52 + 20 * len(b) + 4, c, 14, MUTED)
box(14, 106, 'Working context', ['What the model is reading right now'], 'small, expensive, fades')
f.arrow(46, 120, 236); f.lines(60, 152, ['Note', 'each fact when', 'it is seen'], size=15, fill=BLUE)
f.arrow(196, 236, 120); f.lines(210, 152, ['Read back', 'before drafting', 'each section'], size=15, fill=BLUE)
box(236, 126, 'Task memory', ['A list of facts, each with its value', 'and where it came from'], 'outlives the conversation', PALE, BLUE)
f.rect(16, 378, 368, 62, '#FFFFFF', BLUE, 1.4); f.text(32, 403, 'Check, in code', 15.5, BLUE, 650); f.text(32, 425, 'Did every noted fact reach the text?', 15)
f.arrow(200, 440, 492, MUTED)
box(492, 106, 'Long-term memory', ['The finished document and its index'], 'outlives the task')
f.save('context-aging/figures/three-tiers-m.svg')

# ------------------------------------------------ agent-context
f = Fig(400, 336, 'Items in the middle get used least', 'A curve: an item near the start or end of a long context is used well, and the same item in the middle is used poorly. A sketch of the shape, not data.')
f.rect(140, 40, 130, 210, '#FDF4F0', rx=0)
f.line(46, 40, 46, 250); f.line(46, 250, 384, 250)
f.raw(f'<path d="M46 66 C95 70 115 120 140 158 C170 200 190 210 208 211 C228 210 245 198 270 158 C300 112 330 72 384 68" fill="none" stroke="{BLUE}" stroke-width="3"/>')
for x, y, c in [(46, 66, BLUE), (208, 211, WARN), (384, 68, BLUE)]:
    f.raw(f'<circle cx="{x}" cy="{y}" r="5.5" fill="{c}"/>')
f.text(58, 58, 'used well', 15, BLUE, 600); f.text(374, 56, 'used well', 15, BLUE, 600, 'end'); f.text(205, 236, 'overlooked', 15, WARN, 600, 'middle')
f.text(46, 274, 'first', 14.5, MUTED); f.text(205, 274, 'middle', 14.5, MUTED, anchor='middle'); f.text(384, 274, 'last', 14.5, MUTED, anchor='end')
f.text(200, 304, 'Where the item sits in the prompt', 15, INK, 600, 'middle')
f.raw(f'<text transform="translate(28 146) rotate(-90)" font-size="15" font-weight="600" fill="{INK}" text-anchor="middle">How well it is used</text>')
f.save('agent-context-is-a-recommendation-problem/figures/position-effect-m.svg')

# ------------------------------------------------ noise floor
f = Fig(400, 580, 'One claim scored three ways', 'A claim is broken into four parts and the document gets three right. Scored whole it earns 0%. Counting parts, 75%. Requiring every part, 0% again.')
f.rect(16, 14, 368, 104, FILL, LINE); f.text(32, 40, 'The claim', 16, INK, 650)
f.lines(32, 63, ['“The nightly job excludes retried events', 'before aggregating, and this changed in', 'the second era of the pipeline.”'], size=15)
f.text(16, 148, 'Broken into four parts', 16, INK, 650)
for i, (s, ok) in enumerate([('a nightly job aggregates this metric', 1), ('retried events are excluded', 1), ('they are excluded before aggregation', 1), ('this differs between the two eras', 0)]):
    y = 162 + i * 46
    f.rect(16, y, 368, 38, '#FFFFFF' if ok else '#FDF4F0', LINE if ok else '#E7B7A3')
    f.raw(f'<circle cx="38" cy="{y+19}" r="10" fill="{BLUE if ok else WARN}"/>' + (f'<path d="M33 {y+19} l4 4 l7 -8" stroke="#fff" stroke-width="2.2" fill="none"/>' if ok else f'<path d="M34 {y+15} l8 8 m0 -8 l-8 8" stroke="#fff" stroke-width="2.2"/>'))
    f.text(58, y + 24, s, 15, INK)
f.text(16, 376, 'Scored three ways', 16, INK, 650)
for i, (s, n, c) in enumerate([('The whole claim, all or nothing', '0%', WARN), ('The share of parts it got right', '75%', BLUE), ('Every part required', '0%', INK)]):
    y = 390 + i * 60
    f.rect(16, y, 368, 52, PALE if n == '75%' else FILL, LINE); f.text(32, y + 32, s, 15, INK); f.text(368, y + 35, n, 23, c, 650, 'end')
f.save('your-eval-has-a-noise-floor/figures/claim-decomposition-m.svg')

# ------------------------------------------------ completion
f = Fig(400, 452, 'Four things that finish at different times', 'The connection closes first, then the process ends, then its output is fully read, then the files are saved. Between the first and the last, the run looks finished and is not.')
f.line(326, 42, 326, 350, BLUE, 1.6)
f.text(326, 30, 'safe to finish', 15.5, BLUE, 650, 'middle')
for i, (n, s, e) in enumerate([('Connection', 'did the stream return?', 142), ('Process', 'can it still run?', 222), ('Output', 'read to the last byte?', 270), ('Files', 'saved and checked?', 326)]):
    y = 68 + i * 70
    f.text(16, y + 4, n, 16, INK, 650); f.text(16 + {'Connection': 98, 'Process': 68, 'Output': 60, 'Files': 46}[n], y + 4, s, 14.5)
    f.rect(142, y + 9, 184, 30, '#FBE3D9', rx=0); f.rect(16, y + 14, 126, 20, '#F1F1F3', rx=3); f.rect(326, y + 14, 58, 20, '#F1F1F3', rx=3); f.rect(16, y + 14, e - 16, 20, BLUE, rx=3)
f.lines(16, 382, ['Looks finished, and isn’t.'], size=16, fill=WARN, weight=650)
f.lines(16, 405, ['Retry in the shaded part and the work runs twice.', 'Shut down there and files are lost.'], size=15)
f.save('completion-is-a-proof/figures/four-clocks-m.svg')

f = Fig(400, 612, 'Who can vouch for what', 'The session runtime vouches that the process is dead and its output complete. The workspace service vouches that the files are saved. The close step reports success only once it holds both receipts.')
def auth(y, a, rows, cant):
    f.rect(16, y, 368, 148, FILL, LINE); f.text(32, y + 28, a, 17, INK, 650)
    f.lines(32, y + 54, ['•  ' + r for r in rows], lead=22, size=15)
    f.rect(28, y + 106, 344, 30, '#FDF0EA', rx=3); f.text(38, y + 126, 'can’t see: ' + cant, 14.5, WARN)
auth(14, 'Session runtime', ['nothing it started is still running', 'the output ends at byte N'], 'whether the files were saved')
auth(174, 'Workspace service', ['which changes were saved', 'which snapshot holds them'], 'whether anything is still running')
f.arrow(200, 322, 376); f.text(212, 354, 'two receipts', 15, BLUE, 600)
f.rect(16, 376, 368, 150, PALE, BLUE, 1.4); f.text(32, 404, 'Close step', 17, INK, 650)
f.lines(32, 430, ['1.  let nothing new start', '2.  finish or stop every session', '3.  scan the files one last time', '4.  save the snapshot, then read it back'], lead=22, size=15)
f.arrow(200, 526, 560); f.rect(76, 560, 248, 38, BLUE); f.text(200, 585, 'report success, release machine', 15, '#FFFFFF', 600, 'middle')
f.save('completion-is-a-proof/figures/completion-authorities-m.svg')

# ------------------------------------------------ retrieval
f = Fig(400, 736, 'A summary against an evidence record', 'The source says daily active is computed over eligible records, per calendar day, after retried events are excluded. The summary keeps only “aggregate eligible records by day”. The evidence record keeps the finding, exact words, source, conditions and open gap.')
f.rect(16, 14, 368, 108, FILL, LINE); f.text(32, 40, 'What the source says', 16, INK, 650)
f.lines(32, 63, ['“Daily active is computed over eligible', 'records only, aggregated per calendar day,', 'after retried events are excluded.”'], size=15)
f.arrow(200, 122, 154, MUTED)
f.rect(16, 154, 368, 172, '#FFFFFF', LINE, 1.4); f.text(32, 182, 'Passed on as a summary', 17, INK, 650)
f.text(32, 208, '“aggregate eligible records by day”', 15.5, INK)
f.text(32, 238, 'Lost:', 15, WARN, 650); f.lines(74, 238, ['the retry exclusion', 'where it came from', 'the exact words'], size=15, fill=WARN)
f.text(32, 310, 'The next agent can’t tell anything is missing.', 14.5, SOFT)
f.text(200, 352, 'or', 15, MUTED, anchor='middle')
f.rect(16, 364, 368, 356, PALE, BLUE, 1.4); f.text(32, 392, 'Passed on as an evidence record', 17, INK, 650)
y = 420
for a, b in [('Finding', 'Daily active excludes retried events.'), ('Exact words', '“…after retried events are excluded.”'), ('Source', 'ops-runbook.md, section 4.2'), ('Conditions', 'eligible records only; per calendar day'), ('Open gap', 'not yet checked against the live table')]:
    f.text(32, y, a, 14.5, MUTED); f.text(32, y + 21, b, 15.5, INK); y += 60
f.save('retrieval-is-not-delivery/figures/evidence-record-m.svg')
