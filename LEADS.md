# LEADS — the hold queue

Each lead states its **kill condition before it runs** (`METHOD.md` G2), and a kill is
container-local. Grades as in `METHOD.md` §4. **None of these is claimed.**

## `001` — the first tasks

### L1. Does `‖T_N‖ / δ_N` stay below 1? (numerical test of Hypothesis R)

**Question.** The paper's one data point is `‖C‖/δ_N ≈ 0.827` at `N = 30030` on a finite model
(`PAPER.md` §1.3). R needs the ratio `≤ 1` for all large `N`. The operator exists at the main
scale `c = 1` only for `N > e¹⁰ ≈ 22026` (§2.3.2), so "small cases" start there.

**Plan.** Rebuild the paper's finite model (Appendix B.4): the kernel `E_N(s_i, s̄_j)` on the
two boundary lines `Re s = 1/log N` and `1/8`, trapezoidal nodes, `L′/L` of the odd characters
by the Hurwitz formula. First reproduce `N = 30030` (extreme eigenvalues `−0.353421`,
`0.357462`); then run a family of `N` from `2.5·10⁴` to as far as the cost allows, at least three
`N` per decade, including both `𝔖`-extremes (powers of 2 and primorial-type `N`). Record the
ratio against `N` and against `𝔖(N)`.

**Container**, stated with the kill: node count, height, mesh and prime cutoff, each doubled
once to show the ratio is stable to the digits reported (`G3`).

**Kill condition, stated first.** R is **numerically doubtful in this container** if, with the
container stable under doubling, `‖C_N‖/δ_N` exceeds 1 at any tested `N`, or fits an increasing
trend (a positive power of `log N`) that crosses 1 before `10¹⁸`. The lead **dies as a method**
if the 30030 reproduction misses the paper's eigenvalues by more than `10⁻³`, until the
discrepancy is explained. A pass is grade N and never a bound: the finite model does not bound
the operator's truncation error, as the paper says.

**Also measure:** the HS norm, against the GRH baseline `(log N)²` (`PRICES.md`), to see how
much of the gap is cancellation between `P_N`, `D_N`, `K_N`.

### L2. An explicit `N₀`

**Done in `001`, grade N** (`CLAIMS.md` C11): under R(N) for every even `N > e¹⁰`, the paper's
explicit pieces give Goldbach for even `N ≳ 2.2·10⁷`, far below the verified `4·10¹⁸`.

**Open.** (a) Re-derive (2.38) and the bound `|r(N)| ≤ Q_N‖T_N‖` of Thm 7.1 by hand, so C11 rests
on grade K inputs rather than on read constants. (b) Replace the crude prime-power bound by an
exact count where it binds (it dominates at `N₀`). (c) State the weakest pointwise hypothesis
that suffices: `‖T_N‖ ≤ κ c_ϕ𝔖(N)/Q_N` (minus the prime-power part) for an explicit `κ < 1`
from an explicit `N₁ ≤ 4·10¹⁸` (`PRICES.md`). (d) Choose `ϕ` to minimise `Q/c_ϕ` (now `≈ 35.1`).

**Kill condition, stated first.** The lead's conclusion ("effectivity reduces to the form of the
hypothesis") dies if (a) finds a constant in Thm 7.1 or (2.38) that is not explicit, for example
a `≪` hidden in the Riesz-vector bound, or a lower bound on `N` beyond `N > e¹⁰` in Thm 7.1.

### L3. Formalise the reduction in Lean, on grh-lean

**Target.** A Lean statement: *GRH for primitive Dirichlet characters* ∧ *a norm bound on `T_N`*
⟹ *the weighted Goldbach estimate*, with GRH taken from grh-lean's
`PrimitiveDirichletLZerosOnLine` (`PAPER.md` §1.4) as a **hypothesis**, never an axiom.

**Order.** Unconditional pieces first, each small:
1. **Lemma 3.1**, the finite projection `G(N) = D(N) − P(N)` by odd-character orthogonality
   (2.1)–(2.3). Finite sums over `DirichletCharacter ℂ N`; Mathlib has the orthogonality.
2. **Thm 6.1**, the zero–norm dictionary, for a finite self-adjoint matrix first (the
   paper's own finite model, Prop B.5), then for compact self-adjoint operators.
3. The Cauchy–Schwarz step `|⟨Tv, v⟩| ≤ ‖T‖‖v‖²` with the identity (7.17) taken as a
   hypothesis, so the analytic middle (Mellin inversion, the Hardy space, the Beta model)
   can come later.

**Toolchain.** grh-lean is pinned to `leanprover/lean4:v4.35.0` and Mathlib
`56a00585…` (riemann `COMPARISON.md` §8.1); this project will pin the same, so the GRH
statement matches by name. Building grh-lean in full is not needed: the statement file imports only
Mathlib.

**Kill condition, stated first.** The plan to *build on* grh-lean (rather than restate GRH
locally) dies if the paper's GRH(N), stated for `L(s, χ*)` with `χ*` primitive of conductor
dividing `N`, cannot be derived from `PrimitiveDirichletLZerosOnLine` without a lemma about
`DirichletCharacter.LFunction` at imprimitive characters that Mathlib lacks. Then restate it
locally and record the seam.

### L4. The Cayley–Dickson ladder: is there a genuine ℍ rung for a binary problem?

**State after `001`.** The first reading is **nominal**: Li–Liu's ℍ is a slice extension and
their Fueter equation is automatic (`FAILURES.md` #1, container-local). The lead is what is left:
riemann-overlay `LEADS.md` 448(b) (<https://github.com/LaPingvino/riemann-overlay/blob/bdb42f6/LEADS.md>)
puts the claimed GRH proof on the ℂ rung, with the ℍ rung reached, if at all, through quaternion
orders and their theta series.

**Question.** Is there a quaternionic squeeze (a theta series of a Hurwitz or other maximal order,
with the divisibility under composition that 448(b) asks for) whose output controls a **binary**
additive count like `G(N)`, rather than a prime sum `ψ(x)`? The norm form of ℍ counts
representations as sums of **four** squares; a binary problem would have to enter through
something else, for example a pair of `L`-functions as in `E_N(s, z̄)`.

**Second question (PAPER.md §3 (ii)).** Does riemann-overlay's ℂ-rung method, the squeeze that
gives a one-sided bound on a prime sum, say anything about `G(N)` without S or R? The
grh-lean endgame consumes a bound on a **sum over primes in progressions**; `G(N)` is a **binary
correlation**, and the paper's route from GRH to it goes through exactly the norm bound S or R
assumes. **Kill condition for (ii), stated first:** it dies if every step of the ℂ-rung method
that is read (riemann `COMPARISON.md` §8.5, §10) outputs only linear sums `Σ λ(n)f(n)`, so that
a binary sum would need a separate correlation input of S's strength.

**Kill condition, stated first.** The lead dies in the container of maximal quaternion orders
if 448(b)'s own check (2) fails, that is, no integral normalisation of quaternionic theta lifts
with multiplicative `p`-adic divisibility exists. It also dies for Goldbach specifically if a
literature search finds no route from a squeeze on a prime sum to a binary correlation that
does not pass through a hypothesis of S's strength (C8). **Grade: conjecture, unsupported by
anything read so far.**

### L5. What do S and R imply besides Goldbach?

**Question.** By (5.8), a bound on `‖T_N‖` bounds `E_N(s, z̄)` pointwise on the strip. `E_N`
contains the two difference families `m = n + kN` (shifted prime correlations
`Σ Λ(n)Λ(n+kN)`) as well as the Goldbach family, minus their Beta model. Do S or R imply a
twin-prime-type asymptotic for shifts `kN`, averaged over `k`, or for each `k`?

**Why it matters.** If R implies statements that are themselves open and of Goldbach's
strength, the hypothesis is not a "spectral" input but a disguised form of the conclusion, and
this should be said with a theorem.

**Kill condition, stated first.** The lead dies if the difference families' contribution to
`E_N(s, z̄)` on the strip is shown to be controlled unconditionally under GRH to within `δ_N`,
so that R says nothing new about them.

### L6. Re-mine the unread sections

§3.1–3.2, §3.4, §4.1–4.4, §5.2–5.3, §6.1–6.2, the proof of Thm 6.2, §6.5 and §7.1 were not
read in `001` (`PAPER.md` §0). C5 and C6 depend on the proof of Thm 6.2. **Kill condition:** C6
is withdrawn if any of them uses GRH for even characters or RH for ζ.
