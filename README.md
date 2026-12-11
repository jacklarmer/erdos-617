# Erdős problem 617

**Research drafts for review · Version 1.1 · 11 December 2026**

This repository presents a candidate proof of the Erdős–Gyárfás balanced-coloring conjecture for **every integer $r \ge 10^8$**. Two companion notes restrict what a counterexample could look like for $r \ge 13$. The full problem remains open here.

[Read the main paper (PDF)](cutoff8.pdf) · [Read the seven-cell note (PDF)](seven.pdf) · [Report a gap](https://github.com/jacklarmer/erdos-617/issues)

## The question

Color every edge of the complete graph on $r^2+1$ vertices using $r$ colors. Can we always find $r+1$ vertices whose edges omit at least one color? [Erdős and Gyárfás](https://doi.org/10.1016/S0012-365X(98)00323-9) conjectured that the answer is yes for every $r\ge3$. See [Erdős problem 617](https://www.erdosproblems.com/617).

The [public cutoff tracker](https://teorth.github.io/optimizationproblems/constants/101a.html), checked on 11 December 2026, lists a cutoff of $2^{143}$ and individual results through $r=12$. Combining those individual results with this draft, if correct, leaves **$13\le r<10^8$**. The drafts build on [Robert Sneiderman and OpenAI GPT-6.2 Astra's work](https://github.com/Robby955/erdos-617-fixed-cases/tree/main/cutoff). No priority claim is made.

## What the papers do

The main paper starts from a hypothetical coloring in which every set of $r+1$ vertices sees every color. It locates a monochromatic clique of size $r$ and uses its vertices as representatives. In any other color, each outside point touches just one or two representatives. The proof estimates how many representatives a random independent set forces us to change. Applying the estimate with one or two points fixed recovers the missing cliques and leads to a counting contradiction.

The notes group each representative with all outside points that touch only that representative in the second color. The deficit of a group is $r$ minus its size. Call an outside point touching two representatives a double.

* For **every** second color, the eight-cell note finds a group with deficit at least $r/9$. Choosing a color with the fewest doubles leaves between one and eight groups meeting that threshold.
* For **any second color with at most $r$ doubles**, the seven-cell note finds between one and seven groups with deficit at least $r/8$. A color minimizing the number of doubles always qualifies. The argument samples doubles to bound the number of missing edges.

The two results use different thresholds. Whether a coloring can satisfy these necessary conditions and still be a counterexample remains unresolved.

| Paper | Typeset | Source | Arithmetic |
| --- | --- | --- | --- |
| A cutoff of one hundred million | [PDF](cutoff8.pdf) | [LaTeX](cutoff8.tex) · [Markdown](cutoff8.md) | [Python](audit8.py) |
| Choosing a color with at most eight large deficits | [PDF](eight.pdf) | [LaTeX](eight.tex) · [Markdown](eight.md) | [Python](audit_eight.py) |
| Choosing a color with at most seven large deficits | [PDF](seven.pdf) | [LaTeX](seven.tex) · [Markdown](seven.md) | [Python](audit_seven.py) |

## Verification and authorship

These arguments and scripts were developed using OpenAI Codex, including separate AI review passes, and published by [@jacklarmer](https://github.com/jacklarmer). The papers have not been externally peer-reviewed or checked in a proof assistant. The probabilistic extension estimate (5), the missing-pair count (7) and the conditional estimate (9) in the main paper merit independent review.

Run these commands from the repository root with Python 3.10 or later. All scripts use only the standard library.

~~~sh
python audit8.py
python audit_eight.py
python audit_seven.py
~~~

The main checker verifies 86 numerical inequalities. The eight-cell checker tests the parameters for every integer from 13 through 999 and uniform estimates from 1,000 onward. The seven-cell checker tests the parameters for every integer from 13 through 4,999 and uniform estimates from 5,000 onward. The computations use exact arithmetic. They do not search all colorings or certify the graph-theoretic deductions.

The PDFs were typeset with Tectonic. To rebuild them, run the following commands from the same directory.

~~~sh
tectonic cutoff8.tex
tectonic eight.tex
tectonic seven.tex
~~~

Corrections are welcome. Please identify the paper, section and equation or claim in question.

## Earlier version

[Version 1.0](https://github.com/jacklarmer/erdos-617/releases/tag/v1.0) contains the [original candidate cutoff of one billion](cutoff9.pdf) and the [nine-cell note](nine.pdf). Their source files and arithmetic checkers remain available for comparison.
