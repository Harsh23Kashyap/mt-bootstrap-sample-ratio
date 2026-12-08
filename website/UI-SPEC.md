# UI spec: how wide is a compare-mt bootstrap interval?

## Audience and job

A reader who knows machine translation evaluation (the paper's author, a reviewer, a student) opens the page to learn in one screen what the paper showed, what we reproduced, and what our extension measured about the default bootstrap sample ratio. Their job: check one seed's intervals against the claim and take a file away that a script can verify.

## Direction

- Product: an independent check of compare-mt's paired bootstrap, read by people who evaluate translation systems.
- Character: exact, patient, a little dry.
- World: the plain-text report compare-mt prints in a terminal, and the printed significance table in a paper. Paper white, graphite ink, one deep teal ink for the measured thing.
- Moments: the interval ruler (the measured chart) and the bracket pairs in the seed bench.
- Signature: interval brackets. Every BLEU interval is a square bracket pair on one ruler; the ratio 1.0 bracket sits inside the longer ratio 0.5 bracket. The same glyph marks interval values in the copy.

## Type pairing

Hoefler Text for headings (weights 400 and 500), Seravek for text and controls, Menlo for every figure, with tabular numerals. Fallbacks: Georgia, system-ui, ui-monospace. All macOS system faces, so nothing is downloaded.

## Palette and contrast

Light: page #f7f5ef, raised #fffdf8, ink #23211c, secondary #4f4b43, muted #5f5a50, accent ink #0b4141, band tint #d3e4e1, hairline ink at 12 percent. Dark: page #141716, raised #1b1f1e, ink #ebe7de, secondary #c2bdb1, muted #aaa598, accent #8cc9c2, band #22413e. Every text and line pair is declared in palette.json and checked by `prt contrast` (text pairs at least 4.5 to 1, large text and UI lines at least 3 to 1).

## Spacing

4px grid. Steps 4, 8, 12, 16, 24, 32, 48, 64. Page edge 24 on phones, 48 on desktop. Space inside a group is smaller than space between groups.

## Layout archetype

Bootstrap-report split: the first screen holds the question and the paper's Table 1 on the left and the finding with its interval ruler on the right; it stacks to one column under 60rem. Below it sits one application view (the seed bench), then disclosures for the paper, the reproduction, the extension, methods and limits, evidence and sources and licenses.

## Signature visualisation

The interval ruler: one horizontal axis of width ratio. Four seed dots (1.465, 1.406, 1.313, 1.429), the mean 1.403 with its 95 percent interval [1.2996, 1.5060] drawn as a bracket pair, a dashed line at 1.414 (square root of 2) and a solid line at the 1.30 lower bound of the supporting range. The axis carries no other tick labels, so every number on it comes from claims.json.

## Control states

Seed buttons are a radio group: rest (hairline border), hover (raised surface step), focus (3px outline in ink), selected (accent fill, page-colour text, `aria-checked`). The play button reads Play, Pause or Replay. Export is one quiet secondary button. All controls are 44px tall.

## Motion

One user-started playback steps through the four seeds, 900 ms per step, then stops. It pauses when the tab is hidden. Under reduced motion the Play button is hidden and the bench shows the chosen seed statically. Bracket widths change with a 160 ms ease-out on transform only.

## Copy tone

Plain statements with denominators. Settings named in each heading (lines 1,001 to 2,445, ratio 0.5 against ratio 1.0, 4 of 4 seeds). No exclamation marks, no trailing periods on labels. The inconclusive verdict is stated in the finding, not softened.

## Redaction

The site shows no model-generated or scraped text, only scores and interval widths, so no redaction applies.

## References used

1. compare-mt's own text report (the tool's printed bootstrap summary): monospace figures and bracketed intervals.
2. The paper's Table 1 layout: the left column reproduces it as a small two-system table.
3. Tufte-style dot plots for few points: one axis, no grid, labels on the marks.
4. Unslop by Damir Sokolovsky (CC BY 4.0): quiet chrome, one accent, sentence case, no glow.
5. Our /ui skill's 200 and 250 percent text rules: pair-list and stack-grid layouts that stack instead of squeezing.
