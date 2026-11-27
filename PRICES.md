# PRICES — what each hypothesis buys, in the project's currency

**The currency** is the operator norm `‖T_N‖`, because the paper's master estimate (7.18),
`|G(N) − c_ϕ𝔖(N)| ≤ Q_N ‖T_N‖` with `Q_N ≪_ϕ 1`, turns every bound on it into a bound on the
Goldbach error at the same scale. A hypothesis's **price** is the factor by which it asks the
norm to fall below what GRH alone gives. Rows are read from the paper unless tagged.

| supplier | norm bound | Goldbach error it buys | price against GRH | source |
|---|---|---|---|---|
| GRH(N) alone | `‖T_N‖ ≤ ‖T_N‖_HS ≪ (log N)²` | none: `(log N)²` exceeds the main term `≍ 𝔖(N)` | 1 (the baseline) | Thm 6.2 (statement) |
| Hypothesis S, any `h → ∞` | `‖T_N‖ ≤ 𝔖(N)/(2h(N)√(1−η_N))` | `O_ϕ(𝔖(N)/h(N))`: the asymptotic, at any rate | `≍ h(N)(log N)²/𝔖(N)`: **a power of `log N` times `h`** | (2.28), (2.29) |
| Hypothesis R | `‖T_N‖ ≤ δ_N = √(𝔖(N)/N)(log N)^{3/2}` | `O_ϕ(δ_N)`, square-root quality | `≍ √(N/𝔖(N)) (log N)^{1/2}`: **a power saving, `N^{1/2}`** | Thm 6.1, Thm 1.2 |
| Goldbach for one `N` (prime pairs exist) | `‖T_N‖ < (c_ϕ𝔖(N) − G_pp(N))/Q_N` suffices | `G(N)` above the prime-power part | `≍ (log N)²/𝔖(N)` up to `ϕ`-constants | (7.18) and `tools/n0_under_R.py`'s bound for `G_pp` **[I]** |

## Reading the list

* **The two hypotheses are far apart in price.** S asks only for a saving of `(log N)² · h(N)`
  over the baseline; R asks for `N^{1/2}`. The paper's own baseline is got *"without requiring
  cancellation between the components of the residual"* (§6.4, **[read]**): the three parts
  `P_N`, `D_N`, `K_N` are bounded separately. So S is the statement that these three cancel to
  `o(1)` relative to `𝔖(N)`. **[inferred]** That cancellation is the whole content of the
  Goldbach asymptotic for this weight; S does not purchase it from elsewhere, it assumes it in
  a uniform form (`CLAIMS.md` C8).
* **For existence alone the price is lower still:** the last row needs only a fixed fraction of
  `𝔖(N)`, not `o(𝔖(N))`. Neither S nor R is shaped to this; a hypothesis of the form
  `‖T_N‖ ≤ κ · c_ϕ𝔖(N)/Q_N` with an explicit `κ < 1` from an explicit `N₁` would buy Goldbach
  from `N₁` on. **[inferred]** Filed as part of `LEADS.md` L2.
* **The one number on the table.** At `N = 30030`, the paper's finite model gives
  `‖C‖/δ_N ≈ 0.827`, that is `‖C‖ ≈ 0.3575` (extreme eigenvalues `−0.353421`, `0.357462`;
  Appendix B.4, **[read]**, uncertified). That is a factor `≈ (log N)²/‖C‖ ≈ 297` below
  `(log N)² ≈ 106.3` there **[arithmetic; the baseline's constant is not stated, so this
  compares orders, not bounds]**. Whether that
  ratio holds as `N` grows is `LEADS.md` L1.
