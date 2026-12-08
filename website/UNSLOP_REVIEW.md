# Unslop review

Method: Unslop by Damir Sokolovsky (CC BY 4.0, commit 620163e), signs list in references/signs.md. Screens looked at as images: qa/screenshots/desktop-home.png, tablet-text-200.png and phone-text-250.png (3 of 3 allowed).

## Audit before fixes

Light slop: no gradients, glows, emoji, badges, uppercase tracked labels or pulsing elements were present. Signs found:

- Type: Hoefler Text renders old-style figures in headings, so "1,001" and "1.0" read as "1,oo1" and "I.o" next to lining figures in the body. Fixed with lining numerals on headings and summaries.
- Layout: the h1 broke inside "compare-mt" at the hyphen. Fixed by keeping the tool name on one line on screens of 40rem and wider; at 250 percent text on a phone the name must still break, or the page overflows (QA caught this once).
- Chart labels: on the interval ruler, "1.30" sat on top of "1.2996", and "mean 1.403" overlapped the seed dot at 1.406. Fixed by moving 1.30 to the top row beside 1.414 and the mean label to the left of its dot.
- Copy: automatic hyphenation split words such as "classic" and "system" across lines in body text. Turned off for paragraphs and list items.

## Kept on purpose

- One accent (deep teal ink #0b4141) used for the headline figure, the interval bracket, the selected seed and links. Chrome stays on the paper and graphite ramp.
- The signature: square bracket pairs for intervals, in the ruler and the seed bench.
- One measured chart (the ruler) and one application view (the seed bench).

## After fixes

QA ran 4 times in all: first run 5 failures (status text squeezed, export note overflow at 250 percent, layout shift 0.21 and 0.14), second run pass, third run after these Unslop fixes 1 failure (the h1 overflow above), fourth run 39 of 39 checks passed. Reports from the failed runs are in qa/history/. Screenshots were not reopened, to stay within the 3-image limit.
