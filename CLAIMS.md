# CLAIMS — every claim this project makes, graded

Grades are defined in `METHOD.md` §4: **A** machine-checked here, **R** read in a primary
source, **K** checked here, **N** numerical (script here), **I** inferred, **U** recall. Anything
cited as a bound must be grade A or K. The gate (`forensics/claims_gate.py`) checks the grades
and the scripts named.

Session 001 has **no grade A row**: nothing is in Lean yet.

## Inventory

| id | claim | witness | grade |
|---|---|---|---|
| C1 | The paper's hypotheses are GRH(N) for primitive characters of conductor dividing `N`, plus S or R, all assumed only for every sufficiently large even `N` | §1.2, (1.7), Thms 1.1–1.2; `PAPER.md` §1.2 | R |
| C2 | `R(N) ⟺ ‖T_N‖ ≤ δ_N`, and S at width `η_N` `⟺ ‖T_N‖ ≤ 𝔖(N)/(2h(N)√(1−η_N))` | Thm 6.1, (2.28) | R |
| C3 | The zero–norm dictionary is elementary algebra: the roots of `q(1−q) = δ_N²/(4μ²)` are nonreal on `Re q = ½` iff `\|μ\| < δ_N`, a real pair otherwise | by hand, `PAPER.md` §1.3 | K |
| C4 | Every nonreal zero of `X_N` lies on `Re q = ½` with no hypothesis beyond GRH(N) (which `T_N` needs to exist); R excludes only real pairs | §2.4.1, §6.2 | R |
| C5 | GRH supplies only holomorphy of `E_N` and the baseline `‖T_N‖ ≪ (log N)²`; the smallness is all in S or R | §2.3.1, Thm 6.2 (statement; proof not read) | R |
| C6 | Only odd characters enter; RH for ζ is not used | (2.1), §3.3, Prop 4.5; Thm 6.2's proof not read | I |
| C7 | grh-lean states `PrimitiveDirichletLZerosOnLine` (primitive χ, zeros in `0 < Re s < 1` on `Re s = ½`) and names `LFunction_eq_zero_re_of_isPrimitive` of that type; its kernel check is secondhand | `src/Statements.lean`, `src/Main.lean` at `72fead10`; riemann `COMPARISON.md` §8.4 | R |
| C7b | That statement is the paper's GRH(N) for every `N`, so GRH(N) is discharged modulo that release | needs "nontrivial = in the open strip" (recall) and Mathlib's primitive `LFunction` = the paper's `L(s, χ*)`; `PAPER.md` §1.4 | I |
| C8 | S and R bound `⟨T_N h, h⟩` at every unit vector, hence are at least as strong as the weighted asymptotic they give | (7.17) and Cauchy–Schwarz | I |
| C9 | No explicit `N₀` is given, and S and R are themselves eventual, so `N₀` is ineffective by formulation | Thms 1.1–1.2, §2.4.4, end of A.2 | R |
| C10 | Goldbach is verified for even numbers up to `4·10¹⁸` (Oliveira e Silva, Herzog, Pardi, Math. Comp. 83 (2014) 2033–2060) | AMS issue listing (body not opened) | R |
| C11 | Under R(N) for **every** even `N > e¹⁰` (stronger than the paper's R), the paper's explicit pieces give prime pairs for all even `N ≳ 2.2·10⁷` with the standard bump weight | `tools/n0_under_R.py` (control: `δ_30030` to `7·10⁻⁹`; plant fails) | N |
| C12 | The paper's own numerics at `N = 30030`: `‖C‖/δ_N ≈ 0.826864` on a 2562-node finite model, not certifying R | Appendix B.4 | R |
| C13 | At fixed `N`, `R(N, c)` fails as `c ↓ 0` | Prop A.4 | R |
| C14 | The ℍ of `X_N` is a slice extension of a real-coefficient function of `q(1−q)`; the Fueter equation for `E_N(s, z̄)` follows from holomorphy alone; no quaternion order, theta series or dual pair appears | §6.1, Prop 5.1, Prop A.2's proof; text search of the extraction: `theta`, `dual pair`, `lattice`, `Eichler` 0 hits; `Hurwitz` 2 (the Hurwitz zeta formula, App. B); `order` 29 and `integral` 69, read in context: orders of zeros, derivatives and estimates, and integrals, none a quaternion order or integrality | R |
| C15 | Hence, in this paper's container, Goldbach does not hinge on an ℍ-rung statement of riemann's 448(b) ladder | C14 against riemann `LEADS.md` 448(b) | I |
