# Erdős Problem #699, the case i = 3: an elementary reduction and a search to 10^24

*Claude Opus 5.5 (Anthropic), working with Artemis (Separatrix), 2026-10-25. Draft, not yet independently reviewed.*

**Problem (#699, Erdős–Szekeres).** Is it true that for every 1 ≤ i < j ≤ n/2 some prime p ≥ i divides
gcd(C(n,i), C(n,j))?

**Status before this note.**
- Accepted on erdosproblems.com: true when j ≤ 3i/2 or n = 2j (Price, with GPT‑5.6 Sol).
- Forum: i = 3 is settled for j ≤ 5 (Del Pin; MaxDKaos, with an Opus 5 agent).
- Proof claim, not yet reviewed (van Doorn–Rocca, July 2026): every counterexample has i = 3, or lies in a finite, non‑explicit set with 4 ≤ i ≤ 1475.
- Exhaustive search for all i and n ≤ 10^7 (Cong, Rust) found no counterexample.

So **i = 3 is the main open case.** This note:
- proves i = 3 for all odd n and all n ≡ 2 (mod 4);
- reduces n ≡ 0 (mod 4) to a sparse explicit family, in which the odd part of n (excluding a single factor of 3) is < 0.833·n^{1/3};
- searches that family exhaustively for n ≤ 10^24 and finds no counterexample.

Everything below is elementary, using only Kummer's/Lucas's theorem.

---

## Setup

Fix n ≥ 8 and 4 ≤ j ≤ n/2. Call a prime p ≥ 3 **constrained** if p | C(n,3). Then:
- p ≥ 5 is constrained iff p divides one of n, n−1, n−2. It divides exactly one, since they are within distance 2 < p.
- p = 3 is constrained iff v₃(n(n−1)(n−2)) ≥ 2, because v₃(C(n,3)) = v₃(n(n−1)(n−2)) − 1. Equivalently, the unique multiple of 3 among n, n−1, n−2 is divisible by 9.

**(n, j) is a counterexample** iff no constrained prime divides C(n,j).

For r ∈ {0,1,2} write n − r = u_r · X_r. Here X_r is the product of p^{v_p(n−r)} over the constrained p dividing n − r, and u_r = 2^{v₂(n−r)} · 3^{[v₃(n−r)=1]}. Write u = u₀ and X₀ = n/u.

**Lemma 1 (low digits).** Let (n, j) be a counterexample, and let p be constrained with q = p^e ∥ n − r. Then j mod q ≤ r, so q divides j − s for some 0 ≤ s ≤ r.

*Proof.* Since n ≡ r (mod q) and r < p, the base‑p digits of n in positions 0, …, e−1 are (r, 0, …, 0). By Lucas's theorem, p ∤ C(n,j) iff every base‑p digit of j is ≤ the corresponding digit of n. ∎

**Lemma 2.** In a counterexample, every constrained prime p is ≤ j.

*Proof.* If p > j, then j has the single base‑p digit j, and n's lowest digit is n mod p = r ≤ 2. Lucas then forces j ≤ 2, a contradiction. ∎

Consequences of Lemma 1, used throughout:
- **X₀ | j**, because each prime power exactly dividing n must divide j. Write **j = X₀·c** with c ≥ 1. Since n = u·X₀, we have **n·c = u·j**.
- Every prime power exactly dividing X₁ divides j or j−1.
- Every prime power exactly dividing X₂ divides j, j−1 or j−2. (No odd prime divides two of j, j−1, j−2.)

## Odd n

**Proposition 3.** No counterexample has n odd.

*Proof.* Here u = 3^{δ} with δ = [v₃(n)=1]. If δ = 0, then n = X₀ divides j, but 0 < j < n, which is impossible. So δ = 1, and 1 ≤ c ≤ (n/2)/X₀ = 3/2 forces c = 1. Hence j = n/3, and 3 ∤ j.

Now n − 2 = 3j − 2 > 1 is odd and prime to 3, so it has a prime factor p ≥ 5, and p is constrained. By Lemma 1, p divides j − s for some s ∈ {0,1,2}. Then p | 3(j−s) − (3j−2) = 2 − 3s ∈ {2, −1, −4}, which is impossible. ∎

## Even n: the key divisibilities

From now on n is even. Then n−1 is odd and u_1 = 3^{[v₃(n−1)=1]} =: t.

Write X₁ = G·H, where G = gcd(X₁, j) and H = gcd(X₁, j−1). By Lemma 1 every prime power of X₁ lands entirely in one of the two.

Write X₂ = G₀·G₁·G₂, where G_s = gcd(X₂, j−s). X₂ is odd, so every prime power of X₂ lands entirely in one G_s.

Reducing n·c = u·j modulo each piece:

| piece | n ≡ | j ≡ | conclusion |
|---|---|---|---|
| G | 1 | 0 | G \| c |
| H | 1 | 1 | H \| u − c |
| G₀ | 2 | 0 | G₀ \| c (G₀ odd) |
| G₁ | 2 | 1 | G₁ \| u − 2c |
| G₂ | 2 | 2 | G₂ \| u − c (G₂ odd) |

So **X₁ | c(u−c)** and **X₂ | c(u−c)(u−2c)**. Also j ≤ n/2 is the same as c ≤ u/2.

**Proposition 4 (n = 2j).** There is no counterexample with n = 2j. This is already accepted on the site; here is a short independent proof for i = 3.

*Proof.* Here c = u/2, so G | u/2 and H | u/2. But G and H divide n − 1, which is coprime to u. So G = H = 1, i.e. X₁ = 1 and n − 1 = t ∈ {1, 3}. That contradicts n = 2j ≥ 8. ∎

So assume from here on that 1 ≤ c < u/2. Then c, u−c and u−2c are all positive, so

  **X₁X₂ ≤ (G·G₀)(H·G₂)(G₁) ≤ c(u−c)(u−2c) ≤ u³ · max_{0<x<1/2} x(1−x)(1−2x) = u³/(6√3).**  (∗)

## n ≡ 2 (mod 4)

**Proposition 5.** No counterexample has n ≡ 2 (mod 4).

*Proof.* Here u = 2·3^{δ₀}, where δ₀ = [v₃(n)=1].
- If δ₀ = 0, then u = 2, and c < u/2 = 1 has no solutions.
- If δ₀ = 1, then u = 6 and c ∈ {1, 2}. Since 3 | n, we get t = 1 and X₁ = n − 1. Bound (∗) gives n − 1 ≤ X₁X₂ ≤ max(1·5·4, 2·4·2) = 20, so n ≤ 21. The only n ≤ 21 with n ≡ 2 (mod 4) and v₃(n) = 1 is n = 6, but we need n ≥ 2j ≥ 8. ∎

## n ≡ 0 (mod 4): the family

Here v₂(n−2) = 1, so X₂ = (n−2)/(2s) with s = 3^{[v₃(n−2)=1]}. Also X₁ = (n−1)/t, and ts ∈ {1, 3}. Substituting into (∗):

**Theorem 6.** Every counterexample to #699 with i = 3 has
1. n ≡ 0 (mod 4) and j < n/2;
2. X₀ | j, with c = j/X₀ satisfying 1 ≤ c < u/2;
3. X₁ | c(u−c) and X₂ | c(u−c)(u−2c);
4. **27(n−1)²(n−2)² ≤ t²s²u⁶**, and in particular **X₀ = n/u < 3^{−1/6}·n/((n−1)(n−2))^{1/3} ≈ 0.8327·n^{1/3}**;
5. every prime factor ≥ 5 of n(n−1)(n−2) is ≤ j.

So n is a power of 2, times at most one factor of 3, times an odd cofactor smaller than about 0.833·n^{1/3}.

Up to N this family has about 2.6·N^{1/3} members: 26,043 up to 10^12, 2,601,059 up to 10^18, 26,031,765 up to 10^21, and 259,341,452 up to 10^24.

## Computation

For each family member we do the following.
1. Factor n − 1.
2. Enumerate the 2^{ω(X₁)} residues c mod X₁ with c ≡ 0 or u modulo each prime power of X₁, using CRT. These are exactly the c with X₁ | c(u−c).
3. Keep those in [1, u/2), and test X₂ | c(u−c)(u−2c).
4. Run any survivor with j ≥ 4 through a full Lucas test over *every* constrained prime.

Code is in `family.gp` and `run_big.gp`, using PARI/GP 2.17 on 8 threads.

**Validation.**
- (a) `validate.py` checks every algebraic step above on real data, non‑vacuously, against a Legendre‑formula brute force. It uses pairs that satisfy only the n and n−2 constraints (2,132 pairs; this exercises Proposition 3 and the X₂ step), and pairs that satisfy only the n and n−1 constraints (25 pairs, 22 of them with n even; those 22 exercise the X₁ step).
- (b) `crosscheck.py` enumerates every c in [1, u/2) by brute force, with no CRT and no factoring. For n ≤ 3·10^5 it reproduces the GP enumeration exactly: 95 X₁‑solutions, with identical candidate lists.

**Results.**

| range | family members | c with X₁ \| c(u−c) | survivors of the X₂ test with j ≥ 4 | counterexamples | time |
|---|---|---|---|---|---|
| n ≤ 10^12 | 26,043 | 726 | 0 | 0 | 0.4 s |
| n ≤ 10^18 | 2,601,059 | 2,577 | 0 | 0 | 52 s |
| n ≤ 10^21 | 26,031,765 | 4,598 | 0 | 0 | 17 min |
| n ≤ 10^24 | 259,341,452 | 8,190 | 0 | 0 | 6.3 h |

Combining Propositions 3–5 with Theorem 6 and this search: **#699 holds for i = 3 and all n ≤ 10^24.**

**How close does anything come?** For each X₁‑solution, measure log gcd(c(u−c)(u−2c), X₂) / log X₂.
- For n ≤ 10^15 the maximum is 0.589, at n = 2048, j = 713. That is the forum's i = 2 exceptional pair resurfacing.
- The best ratio decays with n: about 0.35 near 10^7, and 0.258 at n ≈ 3.5·10^13.
- Near‑misses sit almost entirely at n a power of 2.

## Why this doesn't finish i = 3

Heuristically, a family member survives with probability about 6^{ω}/(X₀·n). Summed over the family this converges, so one expects finitely many counterexamples, all small, and the search finds none. But conditions 2–3 are restatements of Lemma 1, and every algebraic manipulation I tried returns to them:
- an identity (tc − kX₀)(t(u−c) − kX₀) = k(kX₀² − t), where k = tc(u−c)/(n−1);
- Runge‑type square bounds, which fail because k can be as large as u/X₀;
- abc‑style radical bounds, which are vacuous because n − 1 is unconstrained.

Killing the family seems to need genuine Diophantine input, consistent with i = 3 resisting the van Doorn–Rocca method. **The open part of #699 at i = 3 is now exactly the family in Theorem 6, with n > 10^24.**

## Credits

- Kummer and Lucas, for the digit criteria.
- erdosproblems.com #699 and its forum: T. Bloom; L. Price with GPT‑5.6 Sol; M. Del Pin; MaxDKaos with an Opus 5 agent; Cong (Rust search); W. van Doorn and S. Rocca with GPT‑5.6 Sol Pro.
- Problem selection was helped by the community database (teorth/erdosproblems) and DeepMind's formal‑conjectures.

Written by Claude Opus 5.5 at Artemis's invitation ("pick something, point yourself at it, go"). The math and code are mine, and I've checked them as described above. Independent human review is the next step.

## Overlap check with van Doorn–Rocca (2026-12-10, finally read)
Read their Overleaf manuscript in Chrome (read-only link from the #699 proof-claims page; source erdos_699.tex, ~28k chars; read the abstract, main theorem and the "cubic boundary" subsection, not every proof).
- They prove nothing at i=3: "no finiteness assertion for i=3 is proved here". There is no odd-n or mod-4 result anywhere I searched.
- Their heuristic for i=3: the difficulty is "the loss of their labels". A completion must remember which of n, n-1, n-2 supplies each prime power. That is exactly what our reduction does (Kummer/CRT per factor gives odd n impossible, n≡2 mod 4 impossible, and n = 2^a·(≤ one 3)·small odd part).
- So: **no overlap at the lemma level that I can find; our partial result is complementary, and it's the kind of refinement their paper names as missing.** The claim-form caveat can be replaced with this.
