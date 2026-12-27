# Erdős #1181 — exact maxima of q(n, ⌊log n⌋) on the bands e^42 ≤ n < e^44

q(n,k) is the least prime that divides none of n+1, …, n+k. Erdős #1181 asks whether
q(n, ⌊log n⌋) < (1−c)(log n)² for some c > 0 and all large n. This repository is a
**finite computation**; it does not decide the asymptotic question.

Previously published: the exact maximum of q(n,⌊log n⌋) on every band e^k ≤ n < e^(k+1) for
k ≤ 20 (erdosproblemaday.com working report on #1181), 20 ≤ k ≤ 32 (Bitmatico, Zenodo
10.5281/zenodo.25579850) and 33 ≤ k ≤ 41 (our earlier submission, github.com/backlands420/erdos-1181-bands-33-41).
This repository adds the next two bands, **k = 42 and k = 43**, i.e. every n with
e^42 ≤ n < e^44 (up to ≈ 1.29·10^19), with the complete list of maximisers.

| k | band [L_k, U_k] | max q | # maximisers | maximisers |
|---|---|---|---|---|
| 42 | 1739274941520501048 – 4727839468229346561 | 251 | 2 | 4115670330287119274, 4115670330287119275 |
| 43 | 4727839468229346562 – 12851600114359308275 | 251 | 1 | 10506517855794121626 |

Next values in band 43: q = 241 for 13 values of n, q = 239 for 33, q = 233 for 276 (full list of the
52,216 n with q ≥ 215 = 5k in `logs/all_n_q_at_least_5k_k43.txt`).

Consequence: q(n,⌊log n⌋) ≤ 251 for e^42 ≤ n < e^44; the ratio max q / k² is 0.1423 (k=42) and 0.1357 (k=43),
continuing the decrease seen in the earlier tables (0.283 at k=20, 0.187 at k=32, 0.142 at k=41).

Machine-readable table: `table_k42_43.txt` (k L U maxq count maximisers…).

## Method (complete search)

* Primes p ≤ k divide every block of k consecutive integers. For p > k:
  p | (n+1)…(n+k) ⇔ n mod p ∈ {p−k, …, p−1}. So q(n,k) ≥ T ⇔ this holds for every prime k < p < T.
* For each band we take T = 5k and list **every** n in the band with q(n,k) ≥ T (`code/mitm3.cpp`).
  The 11 largest primes in (k,T) have product M > U_k; the admissible residues mod M are sums of CRT
  pieces from two halves A, B (k^5 classes each, sorted) plus one prime enumerated outside. A meet-in-the-middle
  sweep gives every n satisfying those 11 primes exactly once; each is then filtered by the remaining primes in
  (k,T) and its q recomputed. Every residue class is covered, so the list is complete; since max q ≥ 5k in both
  bands, the maximum and the full list of maximisers follow. All arithmetic is exact (unsigned 128-bit).
  Command: `./mitm3 k L U 5k 10 1` (OpenMP). k = 42: 4.1·10^11 candidates, 56 min on 4 cores;
  k = 43: 1.03·10^12 candidates, about 6 h on 2 cores (`logs/e3_42.txt`, `logs/e3_43.txt`).
* Band endpoints L_k = ⌈e^k⌉, U_k = ⌈e^(k+1)⌉ − 1 come from rational upper and lower bounds for e^k
  (Taylor sum + tail), no floating point (`code/bands.py`).

## Checks

1. `python3 code/check.py table_k42_43.txt`: exact endpoints, every listed n in its band, q recomputed from the
   literal big-integer product (n+1)…(n+k). All pass.
2. Every one of the 52,216 entries of `logs/all_n_q_at_least_5k_k43.txt` was recomputed from the literal product:
   all in the band, all q values correct, no duplicates.
3. **Independent program** (`independent/mitm.cpp`): written from scratch by a separate blind reviewer (Claude)
   for our earlier submission, without seeing our code; different decomposition (n = a + M_A·u, window search on u
   with a bucket index). It was validated there against a direct n-by-n search over the whole bands k = 20…23.
   Re-run by us on the new bands: for k = 42 with threshold 251 it returns exactly the two maximisers
   (`independent/log_k42_T251.txt`, 20 min); for k = 43 with threshold 241 it returns exactly the same 14 values of n
   (q = 251 once, q = 241 thirteen times) as our list (`independent/out_k43_T241.txt`, 73 min on 4 cores).
4. Our program reproduces all published maxima for k = 20…41 (earlier repositories).

## Tools

Claude (Anthropic, via Claude Code) wrote the search program, ran it and wrote this text; the independent program was written
by a second Claude agent, blind to our code. No human checked the computation by hand.

## Second check before publishing

A second Claude session wrote review/check2_1181.py from the definition (plain Python, no big products: q is found by testing residues of n+1..n+k). Output: review/check2_1181_output.txt.
- Band endpoints recomputed as ceil(e^k) with 80-digit decimal exp: both bands match.
- The three maximisers have q = 251.
- Every entry of both full logs (43,124 for k = 42 and 52,216 for k = 43) was recomputed: all in their band, all with q >= 5k, all q values as listed. Maxima and counts match the table (k = 43: q = 241 for 13 values, 239 for 33, 233 for 276).
- This checks the lists, not their completeness. Completeness rests on code/mitm3.cpp and the independent program.
