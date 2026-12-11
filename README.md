# Erdős problem 617

**Research draft for review · 11 December 2026**

This repository presents a candidate proof of the Erdős–Gyárfás balanced-coloring conjecture for **every integer $r \ge 10^9$** and a separate constraint on possible counterexamples for $r \ge 13$. The general problem remains unresolved here.

[Read the main paper (PDF)](cutoff9.pdf) · [Read the structural note (PDF)](nine.pdf) · [Report a gap](https://github.com/jacklarmer/erdos-617/issues)

## The question

Color every edge of the complete graph on $r^2+1$ vertices using $r$ colors. Can we always find $r+1$ vertices whose edges omit at least one color? [Erdős and Gyárfás](https://doi.org/10.1016/S0012-365X(98)00323-9) conjectured that the answer is yes for every $r\ge3$. See [Erdős problem 617](https://www.erdosproblems.com/617).

The [public cutoff tracker](https://teorth.github.io/optimizationproblems/constants/101a.html), checked on 11 December 2026, lists a cutoff of $2^{143}$ and individual results through $r=12$. If the argument here is correct, the remaining range would be $13\le r<10^9$. The draft builds on [Robert Sneiderman and OpenAI GPT-6.2 Astra's work](https://github.com/Robby955/erdos-617-fixed-cases/tree/main/cutoff). No priority claim is made.

## What the papers do

The main paper starts from a hypothetical coloring in which every set of $r+1$ vertices sees every color. It locates a monochromatic clique of size $r$ and uses its vertices as representatives. In any other color, each outside point touches just one or two representatives. The proof estimates how many representatives a random independent set forces us to change. Applying the estimate with one or two points fixed recovers the missing cliques and leads to a counting contradiction.

The separate note groups vertices that touch exactly one representative. It shows how to choose the second color so that between one and nine groups have size at most $0.9r$. It leaves open whether those configurations can occur.

| Paper | Typeset | Source | Arithmetic |
| --- | --- | --- | --- |
| A cutoff of one billion | [PDF](cutoff9.pdf) | [LaTeX](cutoff9.tex) · [Markdown](cutoff9.md) | [Python](audit9.py) |
| At most nine cells with large deficits | [PDF](nine.pdf) | [LaTeX](nine.tex) · [Markdown](nine.md) | [Python](audit_nine.py) |

## Verification and authorship

These arguments and scripts were developed using OpenAI Codex, including separate AI review passes, and published by [@jacklarmer](https://github.com/jacklarmer). Neither paper has been externally peer-reviewed or checked in a proof assistant. In particular, the probabilistic extension estimate (5), the missing-pair count (7) and the conditional estimate (9) in the main paper merit independent review.

Run these commands from the repository root with Python 3.10 or later. Both scripts use only the standard library.

~~~sh
python audit9.py
python audit_nine.py
~~~

The first script checks 111 numerical inequalities using exact rational arithmetic. The second checks parameters for 987 individual orders from 13 to 999 and uniform estimates for larger orders. These scripts verify the numerical parts of the arguments. They do not search all colorings or certify the graph-theoretic deductions.

The PDFs were typeset with Tectonic. To rebuild them, run the following commands from the same directory.

~~~sh
tectonic cutoff9.tex
tectonic nine.tex
~~~

Corrections are welcome. Please identify the paper, section and equation or claim in question.
