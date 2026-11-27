# PAPER — Li and Liu, "A Conditional Proof of the Goldbach Conjecture", read

**Written `SESSION 001`, 2026-11-27.** Tags, as in riemann-overlay's `COMPARISON.md`:
**[read]** checked here against the paper or another primary source, at the place named;
**[checked here]** re-derived or recomputed in this session (the script is named);
**[inferred]** this session's reading, not in the source; **[RECALL, UNVERIFIED]** from
memory, not confirmed in a source this session; **[secondhand]** reported by someone else
and not checked here. Nothing here is a verdict on the paper. Grades for single claims are
in `CLAIMS.md`.

## 0. The source

* **News item.** Mathematical Research Center, Shandong University,
  <https://mrc.sdu.edu.cn/english/info/1018/1514.htm>, dated 2026-11-13. It carries the
  abstract and links the PDF. Fetched 2026-11-27 with a plain `curl`, with no bot wall met.
* **The PDF.** <https://mrc.sdu.edu.cn/__local/6/14/8E/28753731EE31D7635BAF60732C2_0C644604_2CE958.pdf>,
  63 pages, 2,943,320 bytes, LaTeX (xdvipdfmx), creation date 2026-11-12,
  **SHA-256 `998f35a787a2f568113fac12caf5a9a799f537e83a5e649be25f3a76ac81bc58`**.
* **Not redistributed.** The PDF states no licence (a search of its text for *licen*,
  *copyright* and *creative* finds nothing), so it is kept outside this repository, at
  `~/Projects/.goldbach-ext/src/` on the operator's machine, with its text extraction.
  Quotations below are short and for comment.
* **What was read.** §1, §2 (the whole outline), §3.3, the statement and proof of
  Prop 4.5, §5.1, the statement of Prop 5.4, §6.3 (Thm 6.1 and proof), the statement of
  Thm 6.2, §7.2–§7.3, §8 and both appendices. **Not read:** §3.1–3.2, §3.4, §4.1–4.4,
  §5.2–5.3, §6.1–6.2 in detail, the proof of Thm 6.2, §6.5, §7.1. Claims below about the
  unread parts say so.
* **Earlier work by the authors, cited by them:** *Theorem (1 + 1.9) on the Goldbach
  Conjecture*, arXiv:2606.05224 (their ref. [9]). Not fetched.

## 1. What exactly is assumed

### 1.1 The objects

For even `N`, with a fixed weight `ϕ ∈ C_c^∞` supported in `[1/3, 2/3]`, `0 ≤ ϕ ≤ 1`,
`ϕ(u) = ϕ(1−u)` **[read, §1.2]**:

* `G(N) = (1/N) Σ_{n+m=N, (nm,N)=1} Λ(n)Λ(m)ϕ(n/N)ϕ(m/N)`, the weighted Goldbach count (1.3);
* `c_ϕ = ∫ϕ²`, and `𝔖(N)` the usual singular series (1.2);
* `δ_N = √(𝔖(N)/N) · (log N)^{3/2}` (1.5).

The route **[read, §2]**: odd characters mod `N` project `G(N) = D(N) − P(N)` exactly
(2.2), with `D` a diagonal and `P` a mean square of twisted prime sums; Mellin inversion turns
`P` into an integral of `P_N(s,z) = (2/φ(N)) Σ_{χ odd} L′/L(½+s, χ) · L′/L(½+z, χ̄)`;
subtracting the exact diagonal `D_N` and a model `K_N` built from Euler's Beta function leaves a
residual `E_N = P_N − D_N − K_N`. On a thin strip `1/log N < Re s < 1/8`, `E_N(s, z̄)` is the
kernel of an operator `T_N` on a Hardy space `H²(strip)`. Then **exactly**
`c_ϕ𝔖(N) − G(N) = ⟨T_N v_N, v_N⟩` (Thm 7.1), with `‖v_N‖² = Q_N ≪_ϕ 1`, and Cauchy–Schwarz gives
`|G(N) − c_ϕ𝔖(N)| ≤ Q_N ‖T_N‖` (7.18).

### 1.2 The three hypotheses, verbatim in content

* **GRH(N)** **[read, §1.2]**: *"Every nontrivial zero of every primitive Dirichlet
  `L`-function whose conductor divides `N` has real part 1/2."* Assumed *"for every
  sufficiently large even `N`"* in Theorems 1.1 and 1.2.
* **Hypothesis S** **[read, (1.7)]**: fix beforehand `h(N) → ∞` with
  `η_N = h(N)²(log N)³/(N𝔖(N)) ≤ 1/4` eventually; for every sufficiently large even `N` with
  GRH(N), `X_N(q)` has no zeros in `Re q > 1 − η_N`. Gives `G(N) = c_ϕ𝔖(N) + O_ϕ(𝔖(N)/h(N))`
  (Thm 1.1).
* **Hypothesis R** **[read]**: for every sufficiently large even `N` with GRH(N), every zero of
  `X_N(q)` has real part ½. Gives `G(N) = c_ϕ𝔖(N) + O_ϕ(δ_N)` (Thm 1.2). R implies S.

Here `X_N(q) = Π_j (1 − 4μ_j(N)² q(1−q)/δ_N²)`, `q ∈ ℍ`, over the nonzero eigenvalues `μ_j` of
`T_N` (1.6); on the complex slice it is `det(Id − 4δ_N^{−2} q(1−q) T_N²)` **[read, §2.4.1]**.

### 1.3 What S and R are, in the paper's own terms

**They are operator-norm bounds.** Thm 6.1 **[read]**: `R(N) ⟺ ‖T_N‖ ≤ δ_N`, and
"no zeros in `Re q > 1 − η`" `⟺ ‖T_N‖ ≤ δ_N / (2√(η(1−η)))`. So S at the prescribed width is
`‖T_N‖ ≤ 𝔖(N) / (2h(N)√(1−η_N))` (2.28). **[checked here]** The algebra is two lines: a
factor vanishes where `q(1−q) = d_j/4` with `d_j = δ_N²/μ_j²`, so `q = ½ ± ½√(1−d_j)`; for
`d_j > 1` the roots are nonreal with `Re q = ½` (spheres in ℍ), for `d_j < 1`, that is
`|μ_j| > δ_N`, they are a real pair placed symmetrically about ½.

Consequences, stated as plainly as the paper allows:

* **Every nonreal zero of `X_N` is on `Re q = ½`, with no hypothesis beyond the GRH(N)
  that `T_N` and `X_N` need in order to exist** **[read, §2.4.1, and checked here]**. R does not place zeros on a line against an alternative; it excludes the
  finitely many **real** pairs `½ ± ½√(1 − δ_N²/μ_j²)`, one for each eigenvalue with
  `|μ_j| > δ_N`. The paper itself likens these to Siegel zeros (§2.4.4). R is RH-shaped in
  name; in content it is `max_j |μ_j| ≤ δ_N`.
* **The hypothesis carries all the smallness.** GRH supplies holomorphy of `E_N` on the strip
  (*"GRH supplies holomorphy; the further spectral hypotheses will supply smallness"*, §2.3.1,
  **[read]**), and with it the baseline `‖T_N‖ ≤ ‖T_N‖_HS ≪ (log N)²` (Thm 6.2, statement
  **[read]**, proof not read). That baseline is too weak by the paper's own account (§2.4.3).
* **S and R are at least as strong as what they give, for this weight.** The conclusion bounds
  `⟨T_N v_N, v_N⟩` at one vector; the hypothesis bounds it at every unit vector. **[inferred,
  from (7.17)]**. Through the point-evaluation bound (5.8), `|E_N(s, z̄)| ≤ ‖T_N‖ |1+s||1+z| /
  (8√(d_N(s)d_N(z)))` **[read, statement]**, they also bound the residual pointwise on the
  whole strip, uniformly in height. What that asks of shifted prime correlations
  `Σ Λ(n)Λ(n+kN)` (the two difference families of §2.1.3, which the Goldbach weight's support
  kills but a general test vector does not) is **not worked out here**. It is `LEADS.md` L5.
* **The paper's own evidence for R** is Appendix B at `N = 30030`: a finite model (2562
  nodes on the two boundary lines, height 40, mesh 1/16, prime cutoff `2·10⁵`) gives
  `‖C‖/δ_N ≈ 0.826864 < 1`, and the authors say this *"does not certify Hypothesis R for
  `T_{30030,1}`"* **[read]**. Prop A.4 **[read]**: at a fixed `N`, `R(N, c)` fails as the strip's
  left edge `c/log N` goes to 0, so R is a statement about the scale `c = 1` chosen in advance,
  not a property of the residual as such.

### 1.4 Which part GRH is, and what grh-lean discharges

* **Only odd characters enter.** The projection (2.1) uses the odd characters mod `N`; the
  primitive character inducing an odd character is odd, so its conductor is at least 3
  **[read: (2.1), §3.3, Prop 4.5; the oddness of the inducing character is standard]**. The
  zeta function enters only through unconditional facts: its pole at 1, the functional
  equation and an Euler-summation bound used for the Beta model (§4.4, (2.12), and the
  bound for `|ζ(1−σ−iτ)|` after (6.16), **[read in passing]**). **[inferred]** RH
  for ζ is not used, and GRH is used only for odd primitive characters of conductor dividing
  `N`. The proof of Thm 6.2 was not read, so this stays **[inferred]** for that theorem.
* **The match in grh-lean.** `src/Statements.lean` of <https://github.com/lsernau/grh-lean>
  at commit `72fead102f663d5c7a407964a13dc0cf9d977207` **[read, the copy on this machine]**:

  ```lean
  def PrimitiveDirichletLZerosOnLine : Prop :=
    ∀ (N : ℕ) [NeZero N] (χ : DirichletCharacter ℂ N), χ.IsPrimitive →
      ∀ s : ℂ, 0 < s.re → s.re < 1 → DirichletCharacter.LFunction χ s = 0 → s.re = 1 / 2
  ```

  For a primitive character the nontrivial zeros are the zeros in the open critical strip
  **[RECALL, standard]**, so this is GRH(N) for every `N` at once, over Mathlib's
  `DirichletCharacter.LFunction`. The readable edition's `src/Main.lean` states
  `theorem LFunction_eq_zero_re_of_isPrimitive : PrimitiveDirichletLZerosOnLine`, proved as a
  special case of `LFunction_eq_zero_re : DirichletLZerosOnLine` **[read, the copy on this
  machine]**.
* **The match is a reading, not a theorem.** Taking this statement as the paper's GRH(N) needs
  two steps not checked here: that the paper's "nontrivial zeros" of a primitive `L(s, χ*)` are
  exactly its zeros in `0 < Re s < 1` **[RECALL, standard]**, and that Mathlib's `LFunction` at
  a primitive `χ` of level `d` is the paper's `L(s, χ*)` for the conductor `d | N`. So the
  identification is **[inferred]**.
* **Grade of the discharge.** The statement is **[read]**. That it is kernel-checked and uses
  only the standard axioms is **[secondhand]**: riemann-overlay's full build of the readable
  edition was stopped by choice, and only one compartment (the endgame) was built and
  axiom-checked there (`COMPARISON.md` §8.4). So: **GRH(N) is discharged modulo that
  release**, not proved here. **S or R remains, in full**, and so does the step from the
  weighted asymptotic to prime pairs (§2.3 below).

## 2. Effectivity

* **No `N₀` is given.** Theorems 1.1 and 1.2 hold for *"every sufficiently large even `N`"*
  **[read]**. The paper says the lower bound in Thm 1.1 *"may depend on `ϕ` and the preassigned
  function `h`"* (§2.4.4), and that *"covering every even `N ≥ 4` requires a separate check of
  the finite initial range"* (end of A.2) **[read]**. Thm 6.2's constants are *"absolute"* but
  not given.
* **Ineffective by formulation, not only by proof.** S and R are themselves stated for every
  sufficiently large `N`, with no threshold. So even with every constant explicit, the
  theorems inherit an unnamed `N₀` from the hypothesis. Under S there is also no rate: `h` is
  any function tending to infinity. **[read: the wording of S and R; inferred: the consequence]**
* **The finite range is not the problem.** Goldbach is verified for all even numbers up to
  `4·10¹⁸`: T. Oliveira e Silva, S. Herzog and S. Pardi, *Empirical verification of the even
  Goldbach conjecture and computation of prime gaps up to 4·10¹⁸*, Math. Comp. **83** (2014),
  2033–2060, doi:10.1090/S0025-5718-2013-02787-1 **[read: title, authors, volume, pages and
  DOI from the AMS issue listing, fetched 2026-11-27; the paper's body was not opened]**.
* **What an explicit `N₀` needs, and one computed under a stronger hypothesis.** The pieces
  the paper makes explicit are: Thm 7.1, `|G(N) − c_ϕ𝔖(N)| ≤ Q_N‖T_N‖` for every even
  `N > e¹⁰` with GRH(N), and (2.38), `Q_N ≤ (e²/2π) ∫ |Φ − uΦ′|² du/u` with `Φ = √u ϕ`
  **[read]**. What it does not make explicit: the removal of proper prime powers (§2.5.3 says
  only that representations *"follow readily"*, **[read]**) and any threshold in S or R.
  `tools/n0_under_R.py` supplies a crude prime-power bound and assumes **R(N) pointwise for
  every even `N > e¹⁰`**, which is stronger than the paper's eventual R. With the standard bump
  on `[1/3, 2/3]` (`c_ϕ ≈ 0.16390`, `Q ≤ 5.7558`) and the worst case `𝔖(N) = 2C₂`, it finds
  prime pairs for every even `N ≳ 2.2·10⁷`. That is far below `4·10¹⁸`. **[checked here,
  grade N]**: the control reproduces the paper's `δ_{30030} = 0.432310…` to `7·10⁻⁹`, and a
  planted change of `C₂` by 0.1% fails it. So, on the paper's explicit pieces, **effectivity
  reduces entirely to the form of the hypothesis**: a pointwise R (or a pointwise S with an
  explicit `h`) from a stated `N₁ ≤ 4·10¹⁸` would close the gap with room to spare. The
  eventual form leaves `N₀` unknowable from the paper.

## 3. The quaternionic function and the Cayley–Dickson ladder

**The lead.** riemann-overlay `LEADS.md` `448`(b),
<https://github.com/LaPingvino/riemann-overlay/blob/bdb42f6/LEADS.md> (commit `bdb42f6`,
on its `origin/main`): a ladder of theta squeezes over the composition algebras ℝ, ℂ, ℍ, 𝕆,
with the claimed proof of GRH on the ℂ rung and the open question whether the integrality
bookkeeping survives on ℍ. The question here is whether Li–Liu's quaternionic function puts
Goldbach on the ℍ rung. **This is a lead, not a claim.**

**The first reading: the ℍ here is nominal.** Three observations, each from the paper:

* **The spectral ℍ is a slice extension.** `X_N` has real coefficients and depends on `q` only
  through `q(1−q)`. Its extension to ℍ is the one every real power series has: the same series
  on each complex slice `ℂ_I` (*"intrinsic entire slice regular"*, §6.1, **[read]**). Its
  zeros in ℍ are the complex zeros spread into 2-spheres by conjugation **[read, §2.4.1;
  checked here]**. Every statement the paper uses about it holds on the ordinary complex slice.
  The witness is the paper's own proof of Prop A.2: Thm 6.1's proof *"uses only compactness,
  selfadjointness and the Hilbert–Schmidt property"* **[read]**. No quaternionic fact is used.
* **The Fueter regularity of `E_N(s, z̄)` in `ω = s + zj` is automatic.** The paper's proof is
  that holomorphy in `s` and antiholomorphy in `z` make both terms of `(∂_s̄ + j∂_z)` vanish
  separately (Prop 5.1, **[read]**). Every function holomorphic in `s` and antiholomorphic in
  `z` satisfies it. A search of the text finds *Fueter* only in §1, §2.4.1, §5.1 and §6.1, each
  time as a description; no proof step uses it **[read, by search]**.
* **No arithmetic of ℍ appears.** There is no quaternion order, no quaternionic theta series,
  no dual pair and no integrality. **Witness (G5)**, a search of the text extraction:
  *theta*, *dual pair*, *lattice*, *Eichler*: 0 hits; *Hurwitz*: 2, both the Hurwitz zeta
  formula in the numerics of Appendix B; *order* (29) and *integral* (69), read in context, are
  orders of zeros, of derivatives and of estimates, and integrals; none is a quaternion order
  or an integrality statement; *quaternion* (12): all about `X_N`'s slice extension or the
  Fueter coordinates **[read, by search]**. A search of an extraction can miss words split
  by hyphenation; the hits were read, the misses cannot be.

**Against 448(b).** The ladder's rungs are arithmetic: an integral order, a norm-form theta,
a dual pair, and a divisibility that must survive composition. Li–Liu's ℍ has none of these.
Their argument is analytic (character orthogonality, a Hilbert–Schmidt operator, Cauchy–
Schwarz) and runs on the ℂ slice. **So, in the container of this paper, Goldbach does not hinge
on an ℍ-rung statement**; it hinges on a norm bound for a complex operator, renamed as zero
locations of a function on ℍ. Filed in `FAILURES.md` as #1, as a container-local death.

**What survives, as a lead (L4).** Two questions remain open and are not settled by this
reading. (i) The real content of Goldbach here is a two-variable kernel `E_N(s, z̄)` with
Hermitian symmetry. Is there a genuinely quaternionic object, a theta series of a Hurwitz or
other maximal order, whose squeeze controls a **binary** additive problem as the ℂ rung's
controls a prime sum? (ii) Does riemann's ℂ-rung method itself, applied to `G(N)`, need
anything Li–Liu assume? Neither is supported by anything read here. Both are in `LEADS.md` with
kill conditions.

**Might-mean (`001`):** the paper's real contribution may be the exact identity
`c_ϕ𝔖(N) − G(N) = ⟨T_N v_N, v_N⟩`, which turns Goldbach for one `N` into the size of one
explicitly computable operator, so that the question becomes numerical before it is
theoretical.
