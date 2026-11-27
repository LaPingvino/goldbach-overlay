# goldbach-overlay — a claimed conditional Goldbach, graded

**What this is.** A graded overlay on Jiamin Li and Jianya Liu, *A Conditional Proof of the
Goldbach Conjecture* (Mathematical Research Center, Shandong University, 2026-11-13;
`PAPER.md` §0). The paper claims binary Goldbach for every sufficiently large even `N`, with both
primes in `[N/3, 2N/3]`, assuming GRH for Dirichlet `L`-functions together with one of two
"spectral" hypotheses. This repository says what exactly is assumed, what is effective, what the
quaternionic language does, and what can be checked. **It does not claim Goldbach, and it is not
a verdict on the paper.**

**How it is run.** As a loop, on the pattern of
[riemann-overlay](https://github.com/LaPingvino/riemann-overlay): numbered sessions, every claim
graded, every lead with a kill condition stated before it runs, and a gate that proves itself
by failing on planted inputs (`METHOD.md`).

## In one paragraph (session 001)

The paper's hypotheses S and R are, by its own Theorem 6.1, **bounds on the operator norm** of
a compact self-adjoint operator `T_N` built from Dirichlet `L`-functions mod `N`; R is
`‖T_N‖ ≤ δ_N = √(𝔖(N)/N)(log N)^{3/2}`. GRH supplies only holomorphy and a baseline
`‖T_N‖ ≪ (log N)²`. GRH for primitive characters is now the statement
`PrimitiveDirichletLZerosOnLine` of the grh-lean release, so that part is **discharged modulo that
release**; the norm bound remains in full. No `N₀` is given, and the hypotheses are themselves
eventual; under a pointwise R the paper's explicit constants would give `N₀ ≈ 2.2·10⁷`, far below
the verified `4·10¹⁸` (grade N). The "quaternionic" function is a slice extension of a
real-coefficient function and carries no quaternionic arithmetic.

| read | for |
|---|---|
| [`PAPER.md`](PAPER.md) | the paper, read: assumptions, effectivity, the quaternionic function |
| [`CLAIMS.md`](CLAIMS.md) | every claim, graded A / R / K / N / I / U |
| [`PRICES.md`](PRICES.md) | what each hypothesis costs against the GRH baseline |
| [`LEADS.md`](LEADS.md) | open tasks, each with a kill condition |
| [`FAILURES.md`](FAILURES.md) | dead routes and why they died |
| [`SESSION.md`](SESSION.md) | the numbered log |
| [`METHOD.md`](METHOD.md) | the rules and the gate |

## Checking it

```sh
python -I forensics/claims_gate.py --selftest && python -I forensics/claims_gate.py
python -I tools/n0_under_R.py
```

## Licences

Code: Apache-2.0 (`LICENSE`). Prose: CC BY 4.0 (`LICENSE-docs`). The paper is not
redistributed here; its URL and SHA-256 are in `PAPER.md` §0.
