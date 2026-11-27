# METHOD — how this project is run

This file is the rulebook. It is modelled on riemann-overlay's `METHOD.md` and `LOOP.md`
(<https://github.com/LaPingvino/riemann-overlay>), trimmed to what a young project needs.
Rules are added when an incident pays for them, and each new rule cites its incident.

## 1. What kind of project this is

An overlay on a claimed conditional result: Jiamin Li and Jianya Liu, *A Conditional Proof of
the Goldbach Conjecture* (2026-11-13; `PAPER.md` §0). The deliverable is a **graded map** of
what the result assumes, what it gives, at what cost, and what of it can be checked by
computation or by the Lean kernel. It is **not** a proof of Goldbach and does not claim one.

## 2. The registers

| register | what it holds |
|---|---|
| `SESSION.md` | numbered, append-only session log, one entry per cycle |
| `PAPER.md` | the source read: what is assumed, effectivity, the ladder question |
| `CLAIMS.md` | every claim the project makes, graded (§4), with its witness |
| `PRICES.md` | what each hypothesis buys, and what it costs against the GRH baseline |
| `FAILURES.md` | every death, with its certified reason and its container |
| `LEADS.md` | the hold queue: open leads, each with a kill condition stated first |

Registers accumulate. Older entries are corrected by a dated note beside them, not rewritten.

## 3. The cycle

1. **Scan.** New versions of the paper, replies, the authors' arXiv listing, grh-lean.
2. **Pick one piece** from `LEADS.md`, preferring work that **flattens** (checks a statement,
   fixes a grade, closes a question) over work that builds height.
3. **One wildcard** per cycle, with its kill condition written down before it runs.
4. **Gate.** `python -I forensics/claims_gate.py --selftest` and then without the flag; every
   script cited at grade `N` or `K` is rerun. Commit only inside an `if` on exit `0`.
5. **Log.** One numbered `SESSION.md` entry; annotate the registers the work touched.

## 4. Grades

| grade | meaning | cite as |
|---|---|---|
| **A** | machine-checked in this repository: a Lean declaration whose file exists here | freely |
| **R** | read in a primary source, at the place named | "the paper states" |
| **K** | checked here: recomputed exactly (script named) or re-derived by hand (where written named) | "checked" |
| **N** | numerical: a computation in this repository, with its parameters | "numerically", never as a bound |
| **I** | inferred: this project's reading, not in any source | "on our reading" |
| **U** | recall, unverified | not as evidence |

Lean that lives in another repository (grh-lean) is grade **R** for its statement and
**secondhand** for its kernel check until this project builds it. A computation whose code is
not in this repository is not evidence.

## 5. The rules

| | rule | paid for by |
|---|---|---|
| G1 | **Never weaken a statement to clear a line.** A claim that does not survive is downgraded, not reworded | riemann R4 |
| G2 | **Kill condition stated first**, and a kill is **container-local**: it kills the hypothesis in the container checked, not in the world | riemann R12 (W4, killed and later published) |
| G3 | **At every interface, ask which end binds.** Record *at which parameter values* a numerical check passes, never only that it passed | riemann R9 |
| G4 | **Primary source before relaying.** Fetch it honestly, respect bot walls, record URL, date, size and SHA-256; say what was not read | riemann R11; Joop's standing rule |
| G5 | **No witness, no belief.** A claim of absence ("no `N₀`", "no quaternionic input") names the positive object that witnesses it: a search, an equivalence, a planted failure | riemann R17 |
| G6 | **The code is in the repo.** Grade N or K needs a script here, rerun by the gate | riemann CLAIMS grade N |
| G7 | **A gate proves itself by failing.** Every check ships with a planted bad input that must fail it | riemann `forensics/` |
| G8 | **Separate the hypothesis from the conclusion.** For a conditional result, state what the hypothesis alone already implies, and price the gap between it and what is proved | this project, `001` (S and R are norm bounds) |
| G9 | **A name is not a structure.** A word like *quaternionic*, *spectral* or *Riemann* is checked against what the proof uses before it is linked to anything | this project, `001` (`FAILURES.md` #1) |

**The might-mean sentence.** Each session may carry one unhedged sentence about what a finding
might mean, marked *Might-mean* and not treated as a claim. Findings that kill arrive with more
precision than findings that open; this keeps the record from tilting toward closed doors.

## 6. The forensics gate

`forensics/claims_gate.py` lints the registers, not the mathematics. It checks that every
`CLAIMS.md` row has a known grade, that grade A names a Lean file that exists, that grade N or K
names a script that exists (grade K may instead say where the hand derivation is written), and that no register says, unqualified, that Goldbach is proved.
`--selftest` plants one bad input per check and exits `2` if any plant passes. It is lexical, so
it catches carelessness, not intent: the cheapest way past it should be to say the true thing.

## 7. Reproduction

```sh
python -I forensics/claims_gate.py --selftest && python -I forensics/claims_gate.py
python -I tools/n0_under_R.py            # control must PASS; --plant must FAIL
```

## 8. Licences

Code (scripts, any Lean) is Apache-2.0 (`LICENSE`); prose (the Markdown registers) is
CC BY 4.0 (`LICENSE-docs`). The paper itself is not redistributed (`PAPER.md` §0).
