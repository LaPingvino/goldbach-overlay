# SESSION 001 — 2026-11-27

First session. Project set up at Joop's request as a public overlay, modelled on
riemann-overlay (`METHOD.md` §1), on Jiamin Li and Jianya Liu's *A Conditional Proof of the
Goldbach Conjecture*.

## What was done

| item | where | grade |
|---|---|---|
| Source fetched (news page and PDF, plain `curl`, no wall met); SHA-256 `998f35a7…bc58`, 63 pp.; kept outside the repo (no licence stated) | `PAPER.md` §0 | — |
| What is assumed: GRH(N) plus S or R; S and R are operator-norm bounds (Thm 6.1) | `PAPER.md` §1 | R |
| GRH(N) matched to grh-lean's `PrimitiveDirichletLZerosOnLine` (statement R; the match I); discharged modulo that release | `PAPER.md` §1.4 | R / I |
| Effectivity: no `N₀`, and S and R are eventual, so ineffective by formulation | `PAPER.md` §2 | R |
| `N₀ ≈ 2.2·10⁷` under a pointwise R, with the paper's explicit constants | `tools/n0_under_R.py` | N |
| The quaternionic function against riemann's 448(b) ladder: nominal | `PAPER.md` §3, `FAILURES.md` #1 | R / I |
| Six leads with kill conditions | `LEADS.md` | — |
| Claims gate with planted failures | `forensics/claims_gate.py` | — |

## The findings worth carrying

**1. The spectral hypotheses are the smallness, renamed.** By the paper's Thm 6.1,
`R(N) ⟺ ‖T_N‖ ≤ δ_N`. Every nonreal zero of `X_N` is on `Re q = ½` anyway; R only excludes the
real pairs that come from eigenvalues above `δ_N`. GRH gives holomorphy and `‖T_N‖ ≪ (log N)²`,
which the paper says is too weak. So after grh-lean, **all that is missing is a norm bound**: a
saving of `(log N)²h(N)` for S, of `N^{1/2}` for R (`PRICES.md`).

**2. Effectivity is not where the difficulty is.** Thm 7.1 and (2.38) are explicit for every
`N > e¹⁰`. If R held pointwise from there, Goldbach would follow for `N ≳ 2.2·10⁷` with a crude
prime-power bound, against a verification bound of `4·10¹⁸`. The paper's eventual "sufficiently
large" is inherited from the hypothesis, not from the proof.

**3. The ℍ is a name.** `X_N` is a real-coefficient function of `q(1−q)` extended slice-wise; the
Fueter equation is holomorphy. Goldbach does not hinge on an ℍ-rung statement in this paper's
container. The ladder lead survives only in a different form (L4).

## What was wrong or surprising

* Expected, from the abstract, that the quaternionic structure did work. It does none (G9).
* Expected `N₀` to be the hard part of effectivity. It is not: it is a few lines once the
  hypothesis is pointwise.
* A first draft of the `N₀` script used `Λ(p^k) ≤ log N` for proper prime powers; tightened to
  `(log x)/2`, which moved `N₀` from `6.5·10⁷` to `2.2·10⁷`. The prime-power bound, not `Q δ_N`,
  is what binds at `N₀`.
* Process slip: one fetch command in this session used `cd`. The rule is absolute paths only.

## Gate

`python -I forensics/claims_gate.py --selftest` (every plant caught) and
`python -I forensics/claims_gate.py` (0 findings); `python -I tools/n0_under_R.py` (control
PASS) and `--plant` (FAIL, as it must).

## Next

L1 (reproduce Appendix B's finite model at 30030, then a family of `N`) and L3 step 1
(Lemma 3.1 in Lean).

**Might-mean (`001`):** the exact identity `c_ϕ𝔖(N) − G(N) = ⟨T_N v_N, v_N⟩` turns Goldbach at
one `N` into the size of one computable operator, so the paper's real gift may be a numerical
instrument rather than a proof.
