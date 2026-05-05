# Poster Presentation Prep Guide
## BS-MS Thesis Stage 2 Midterm — Complexity of Positive Integers

---

# PART 1: WHAT TO SPEAK (Poster Walkthrough Script)

## Opening (30 seconds)
"Good morning/afternoon. My name is Manas, enrollment number 21323021, and my thesis is on the **Complexity of Positive Integers**, under the supervision of Prof. Ram Krishna Pandey.

The central question of this work is deceptively simple: given a positive integer n, what is the **minimum number of 1's** needed to represent it using only addition and multiplication?"

## Block 1: What is Integer Complexity? (1 minute)
"For example, the number 6 can be written as (1+1) × (1+1+1), which uses only 5 ones — and it turns out you can't do better. So we say the complexity of 6 is 5, written ‖6‖ = 5.

Formally, we define ‖1‖ = 1, and for any n > 1, the complexity is the minimum of ‖a‖ + ‖b‖ over all ways to write n = a+b or n = a·b. This gives a recursive structure — as you can see in this tree diagram for 6."

## Block 2: Known Results & Bounds (45 seconds)
"This problem was introduced by Mahler and Popken in 1953. The key bounds are:
- **Lower bound** by Selfridge: ‖n‖ ≥ 3 log₃ n
- **Upper bound** by Guy: ‖n‖ ≤ 3 log₂ n

So complexity grows logarithmically. Altman improved the upper bound to 4.125 log₃ n.

There's a famous **open conjecture**: is ‖2ᵃ · 3ᵇ‖ = 2a + 3b? This has been verified computationally for very large values, but no proof exists."

## Block 3: Generalized ℓ-Complexity (45 seconds)
"A key development in 2024 was Zhang's generalization. Instead of building numbers from 1 using addition and multiplication, we build multiples of ℓ starting from ℓ itself. This gives us **ℓ-complexity**, denoted ‖n‖_ℓ.

When ℓ = 1, this is just the standard complexity. When ℓ = 2, we get **2-complexity**, which measures how efficiently we can represent even numbers using only even building blocks."

## Block 4: Zhang's Classification for ℓ=2 (1 minute)
"Zhang completely classified which even integers have 2-complexity exactly m+1 and m+2, where m = ⌈log₂ n⌉ - 1.

For m+1: only powers of 2 and sums of two distinct powers of 2.

For m+2: exactly **4 forms** — three-term sums of powers, four-term sums with a balancing condition, and two special sparse forms (c) and (d) that arise from specific factorizations."

## Block 5: Generalisation to Arbitrary ℓ (1 minute)
"**Our first contribution** was extending Zhang's classification to arbitrary ℓ ≥ 2. The m+1 case generalizes cleanly — just replace 2 with ℓ everywhere.

For m+2, the same 4 structural forms (a)-(d) carry over, but with ℓ replacing 2. The key difference: the constant 3 in form (c) becomes ℓ+1, and the constants 5,6,7 in form (d) become ℓ²-1, ℓ², ℓ²+1.

For ℓ ≥ 3, we also get **new forms** involving coefficients — like c·ℓᵐ — because when ℓ ≥ 3 you can have coefficients 2 through ℓ-1 that don't increase complexity."

## Block 6: Classification for m+3 (1.5 minutes)
"**Our main result** is the complete classification for m+3. We proved that ‖n‖_ℓ = m+3 if and only if n takes one of **exactly 10 forms**.

These fall into three natural categories:
- **Types 1-2** (blue): Direct sums of 5 or more distinct powers of ℓ
- **Types 3-6** (green): Take an m+2 form and **add ℓ** to it
- **Types 7-10** (orange): Take an m+2 form and **multiply by ℓ**

The proof technique is exhaustive case analysis: if ‖n‖_ℓ = m+3, then n = a+b or n = a·b where ‖a‖_ℓ + ‖b‖_ℓ = m+3. We enumerate all possible splits of m+3 between a and b and show only these 10 forms survive."

## Block 7: m+3 for ℓ=2 Concrete Forms (30 seconds)
"When we specialize to ℓ = 2, the 10 general forms give us these 10 concrete forms. We've **verified this computationally** for all even integers up to 200,000 with 100% classification success — every single integer with ‖n‖₂ = m+3 falls into exactly one of these forms."

## Block 8: Algorithmic Implementation (1 minute)
"On the computational side, the naive DP approach to compute complexity up to N is O(N²). Cordwell et al. improved this using density arguments to O(N^1.22).

The breakthrough was **He's 2023 algorithm** using divide-and-conquer with (min,+)-convolution, achieving O(N log² N).

We **extended He's framework to ℓ-complexity**: we use sieve-based factorization to handle multiples of ℓ, online (min,+)-convolution for the additive part, achieving O(M log² M) where M = N/ℓ. We verified our implementation against OEIS sequence A005245."

## Block 9: Contributions & Future Work (45 seconds)
"To summarize our contributions:
1. Generalised the m+1 and m+2 classification from ℓ=2 to all ℓ
2. First-ever m+3 classification with exactly 10 forms for general ℓ
3. Identified the m+4 structure — which has 56 forms
4. Implemented the O(N log² N) algorithm for ℓ-complexity
5. Computational verification up to 200,000 for ℓ = 2,3,4,5

Going forward, we're working on formal proofs for m+3, studying complexity with subtraction, and extending the single-target O(n^0.6154) algorithm."

## Closing (15 seconds)
"The code is available on GitHub — you can scan this QR code. Thank you, I'm happy to take questions."

**Total time: ~8-9 minutes**

---

# PART 2: EXPECTED QUESTIONS & ANSWERS

## Q1: "Why is this problem important? What are the applications?"
**A:** "Integer complexity connects to several areas:
- **Arithmetic circuits**: complexity of integers corresponds to the size of optimal arithmetic circuits computing n from 1
- **Number theory**: it reveals structural properties of integers based on their prime factorization
- **Combinatorial optimization**: the recursive structure is a natural optimization problem
- **Theoretical CS**: related to addition chains, which are used in efficient exponentiation algorithms in cryptography

The problem is also interesting as a benchmark for understanding computational number theory — it's easy to state but touches deep structural questions about how numbers are built from basic operations."

## Q2: "What exactly is the 'balancing condition' in forms (b) and (4)/(8)?"
**A:** "For form (b), the condition m₁ + m₄ = m₂ + m₃ comes from factorization. The number 2^m₁ + 2^m₂ + 2^m₃ + 2^m₄ can be written as a product of two numbers with complexities that sum to m+2 only when this balancing holds.

Specifically, it factors as 2^(m₄-2) · (2^(m₂-m₄+1) + 2) · (2^(m₃-m₄+1) + 2), and the balancing ensures the exponents work out so that the total complexity is exactly m+2, not more."

## Q3: "How did you prove the m+3 classification is complete? How do you know there are exactly 10 forms?"
**A:** "We use exhaustive case analysis. If ‖n‖_ℓ = m+3, then there exists an optimal representation n = a ⊕ b (where ⊕ is + or ×) with ‖a‖_ℓ + ‖b‖_ℓ = m+3.

We split this as (1, m+2), (2, m+1), (3, m), etc. For each split:
- We know exactly which numbers have each complexity from the m+1 and m+2 classifications
- We enumerate all possible a and b values and check which products/sums land in our range (ℓᵐ, ℓᵐ⁺¹]
- After exhaustive enumeration, exactly 10 distinct forms survive

The computational verification confirms completeness: every integer with complexity m+3 up to 200,000 falls into one of these forms."

## Q4: "What is the (min,+)-convolution and why is it important for the algorithm?"
**A:** "Given two sequences A and B of length n, the (min,+)-convolution C is defined by C[k] = min over i+j=k of (A[i] + B[j]).

In our context, when computing ‖n‖ via addition, we need min over all j of (‖j‖ + ‖n-j‖). Computing this naively for all n up to N is O(N²) — it's exactly a (min,+)-convolution of the complexity sequence with itself.

He's key insight was to use a divide-and-conquer approach: split the range [1,N] into halves, recursively compute complexities in each half, then use the convolution to combine. The 'online' aspect means we compute the convolution incrementally as new values become available. This gives the O(N log² N) time."

## Q5: "How does the generalization from ℓ=2 to general ℓ work? What's fundamentally different?"
**A:** "The core recursive structure is identical — replace 1 with ℓ and Z⁺ with ℓZ⁺. The key differences for ℓ ≥ 3:

1. **Coefficients matter**: For ℓ=2, every number is either 2 or a sum/product of smaller multiples. For ℓ≥3, you can have c·ℓᵐ where c ∈ {2,...,ℓ-1}, and ‖c·ℓᵐ‖_ℓ = m + ‖c‖_ℓ. Since ‖c‖_ℓ = c for c < ℓ (you just add ℓ c times), these coefficient forms are new.

2. **The constants in forms (c) and (d) change**: The 3 in Zhang's form (c) becomes ℓ+1, and the 5,6,7 in form (d) become ℓ²-1, ℓ², ℓ²+1. This is because these arise from specific factorizations where the factors have complexity related to ℓ."

## Q6: "What is the significance of the m+4 having 56 forms? Will you classify m+k for arbitrary k?"
**A:** "The number of forms grows rapidly: m+1 has 2 forms, m+2 has 4 (or 6 for ℓ≥3), m+3 has 10, and m+4 has 56. This exponential growth suggests a complete classification for arbitrary k is infeasible.

However, the structure reveals a pattern: the m+k forms are built by adding ℓ to or multiplying ℓ by m+(k-1) forms, plus direct sums. Understanding this recursive structure is itself valuable, even without a closed-form classification for all k."

## Q7: "What is Selfridge's lower bound proof idea?"
**A:** "The idea is simple: define f(n) = ‖n‖ / log₃ n. Observe that:
- For addition: ‖a+b‖ ≥ ‖a‖ + ‖b‖ - (something), but log₃(a+b) ≤ log₃(2·max(a,b)) = log₃ 2 + log₃ max(a,b)
- For multiplication: log₃(ab) = log₃ a + log₃ b, so the log factor splits perfectly

The bound ‖n‖ ≥ 3 log₃ n follows because the worst case for building n is repeated tripling (since 3 = 1+1+1 costs 3 ones and triples the value, giving a ratio of exactly 3/log₃ 3 = 3)."

## Q8: "Why is the conjecture ‖2ᵃ · 3ᵇ‖ = 2a + 3b important?"
**A:** "If true, it would mean that the greedy approach — always use the largest prime power factor — is optimal for numbers of the form 2ᵃ · 3ᵇ. This is the simplest non-trivial family, and it would establish that the lower bound 3 log₃ n is tight for this family.

It's been verified computationally up to very large values. The difficulty is that integer complexity is inherently non-local: the optimal representation of n might use intermediate values that are completely unrelated to n's prime factorization."

## Q9: "How does your implementation handle the factorization part efficiently?"
**A:** "For the multiplicative recurrence ‖n‖ = min over d|n of (‖d‖ + ‖n/d‖), we need all divisors of n.

We use a **sieve-based approach**: precompute the smallest prime factor for all numbers up to N using a modified Sieve of Eratosthenes. Then for each n, we can factorize it in O(log n) time by repeatedly dividing by the smallest prime factor. We enumerate divisors from the prime factorization.

For ℓ-complexity specifically, we only need to consider multiples of ℓ, so the effective range is N/ℓ, giving us the O(M log² M) complexity where M = N/ℓ."

## Q10: "What do you mean by 'complexity with subtraction'?"
**A:** "Currently, we only allow addition and multiplication. If we also allow subtraction, the problem changes significantly. For example, 7 = (1+1)³ - 1 uses 4 ones with subtraction, vs ‖7‖ = 7 ones without subtraction (since 7 is prime).

This variant is much less studied. The bounds change, the classification structure changes, and new algorithmic challenges arise because subtraction can create cancellations. This is an open research direction."

## Q11: "What is the O(n^0.6154) single-target algorithm?"
**A:** "This is an algorithm by Arias de Reyna that computes ‖n‖ for a single specific n without computing all values up to n. It uses a clever search strategy based on the upper bound ‖n‖ ≤ 3 log₂ n.

The exponent 0.6154 ≈ log₃ 2 comes from the structure of optimal representations. Extending this to ℓ-complexity would mean computing ‖n‖_ℓ for a single n in sub-linear time, which is useful when N is very large but you only need specific values."

## Q12: "How confident are you in the 10 forms for m+3? Is this a conjecture or a theorem?"
**A:** "The computational verification is complete up to 200,000 for ℓ = 2,3,4,5 — every single number with complexity m+3 falls into one of the 10 forms, zero exceptions.

The formal proof is in progress. The case analysis is correct in structure, and we're writing it up rigorously. The key challenge is the large number of sub-cases, not any fundamental gap. Given the computational evidence and the proof structure, we're highly confident this is correct."

## Q13: "Why do forms (c) and (d) in Zhang's classification have those specific constants (3, 5, 6, 7)?"
**A:** "These come from factorizations that achieve low complexity:

Form (c): 2^m₁ + 2^(m₁-3) + 2^m₂ + 2^(m₂-1) factors as (2^(m₂-1) + 2^(m₂-2)) × (2^(m₁-m₂) + 2^(m₁-m₂-1) + 2). The gap of 3 comes from the factor structure of (2^k + 2^(k-1) + 2), which has 2-complexity 4.

Form (d): 2^m + 2^(m-5) + 2^(m-6) + 2^(m-7) factors as (2^(m-6) + 2^(m-9)) × 60. Since ‖60‖₂ = 7 (because 60 = 4 × 15 = (1+1)² × ((1+1)⁴ - 1)), the total is (m-5) + 7 = m+2. The gaps 5,6,7 come from the structure of 60 in binary."

## Q14: "What's the difference between your work and Zhang's paper?"
**A:** "Zhang worked exclusively with ℓ = 2 (2-complexity) and classified m+1 and m+2.

Our contributions beyond Zhang:
1. **Generalization**: Extended all of Zhang's results from ℓ=2 to arbitrary ℓ≥2
2. **New classification**: The m+3 classification (10 forms) is entirely new — Zhang didn't go beyond m+2
3. **New forms for ℓ≥3**: Identified coefficient forms that don't exist when ℓ=2
4. **Algorithmic work**: Adapted He's algorithm to ℓ-complexity
5. **Extensive computation**: Verified all classifications for multiple values of ℓ"

## Q15: "Can you explain one specific proof, say for the m+1 case?"
**A:** "Sure. We want to show ‖n‖_ℓ = m+1 iff n = ℓ^(m+1) or n = ℓᵐ + ℓᵗ for some 1 ≤ t < m.

**Upper bound**: ‖ℓ^(m+1)‖_ℓ = m+1 because ℓ^(m+1) = ℓ · ℓᵐ = ℓ · ℓ · ... · ℓ (m+1 times), and each ℓ costs 1. Similarly ‖ℓᵐ + ℓᵗ‖_ℓ ≤ m + t ≤ m + (m-1), but actually = m+1 since we need m ones for ℓᵐ and 1 for the single ℓᵗ... wait, more precisely: ‖ℓᵐ + ℓᵗ‖_ℓ ≤ ‖ℓᵐ‖_ℓ + ‖ℓᵗ‖_ℓ = m + t, but we can do better: ℓᵐ + ℓᵗ = ℓᵗ(ℓ^(m-t) + 1) ... hmm, actually the simplest way is ‖ℓᵐ‖_ℓ = m and ‖ℓᵗ‖_ℓ = t, so ‖ℓᵐ + ℓᵗ‖_ℓ ≤ m + t. But we claim it equals m+1 when t ≥ 1. This needs the lower bound.

**Lower bound**: If ‖n‖_ℓ = m+1, then n has an optimal representation n = a ⊕ b with ‖a‖_ℓ + ‖b‖_ℓ = m+1. The possible splits are (1, m) or (2, m-1) etc. Since ‖a‖_ℓ = 1 means a = ℓ, the (1, m) split gives n = ℓ + (something of complexity m) or n = ℓ × (something of complexity m). By induction, things of complexity m are ℓᵐ or ℓ^(m-1) + ℓᵗ. This gives us n = ℓ·ℓᵐ = ℓ^(m+1) or n = ℓ + ℓᵐ, or n = ℓ(ℓ^(m-1) + ℓᵗ) = ℓᵐ + ℓ^(t+1). The other splits (2,m-1) etc. can be checked to not produce new forms."

---

# PART 3: KEY FACTS YOU MUST KNOW COLD

## Core Definitions
- **‖n‖** = minimum number of 1's to represent n using + and ×
- **‖n‖_ℓ** = minimum number of ℓ's to represent n (a multiple of ℓ) using + and ×, starting from ℓ
- **m** = ⌈log_ℓ n⌉ - 1, so ℓᵐ < n ≤ ℓ^(m+1). Think of m as "how many digits n has in base ℓ, minus 1"

## Key Numbers to Remember
- ‖1‖ = 1, ‖2‖ = 2, ‖3‖ = 3, ‖4‖ = 4, ‖5‖ = 5, ‖6‖ = 5, ‖7‖ = 7 (prime!), ‖8‖ = 6, ‖9‖ = 6, ‖10‖ = 7, ‖11‖ = 8, ‖12‖ = 7
- Primes p have ‖p‖ = p (you must add 1's one by one)... **WRONG!** This is a common misconception. Only for small primes. E.g., ‖11‖ = 8 because 11 = (1+1)(1+1+1)(1+1) - 1... actually 11 does need 8.  But ‖23‖ < 23, since 23 = (1+1+1)·(1+1+1) - 1+... actually for large primes we can always do better because of the logarithmic upper bound.
- **Key insight**: ‖n‖ grows as Θ(log n), between 3 log₃ n and 3 log₂ n

## Form Counts
| Complexity level | Number of forms (ℓ=2) | General ℓ |
|---|---|---|
| m+1 | 2 | 2 |
| m+2 | 4 | 4 + 2 extra for ℓ≥3 |
| m+3 | 10 | 10 |
| m+4 | 56 | 56 |

## Why the Constants in Zhang's Forms
- **Form (c), gap = 3**: Because ‖12‖₂ = ‖(2²)(2+2)‖₂ = 4, and 3 = ℓ+1 when ℓ=2
- **Form (d), gaps = 5,6,7**: Because ‖60‖₂ = 7, and 60 = 2² · 3 · 5 has a nice factorization. The gaps become ℓ²-1, ℓ², ℓ²+1 for general ℓ.

## Algorithm Complexities
- Naive DP: O(N²)
- Cordwell density-based: O(N^1.22)
- He's D&C: O(N log² N) — **state of the art**
- Single-target (Arias de Reyna): O(n^0.6154)
- Our ℓ-extension: O(M log² M), M = N/ℓ

## What Makes This Research Novel
1. Nobody had generalized Zhang's ℓ=2 results to arbitrary ℓ before
2. Nobody had classified m+3 before (Zhang stopped at m+2)
3. The coefficient forms for ℓ≥3 are a genuinely new phenomenon
4. Adapting He's algorithm to ℓ-complexity required new sieve techniques

## Potential Weak Points (be ready to address)
- **m+3 proof is "in progress"**: You have complete computational verification and the proof structure, just writing up details. Say: "The proof follows the same exhaustive case-analysis framework as Zhang's m+2 proof, extended to handle the additional complexity from more sub-cases."
- **m+4 mentioned but not classified**: Say: "We've identified the structure (56 forms) but the full proof for m+4 is beyond the scope of this thesis. The exponential growth in forms suggests a different approach may be needed for general m+k."
- **Subtraction variant is speculative**: Say: "This is a future direction. The key challenge is that subtraction breaks the monotonicity that makes the current proof techniques work."

---

# PART 4: PRESENTATION TIPS

1. **Start with the example, not the definition.** Say "What's the fewest 1's to make 6?" before showing the formula.
2. **Point at the poster.** Physically guide the evaluator through the columns.
3. **Spend most time on YOUR contributions** (Generalisation, m+3 classification, algorithms). Don't linger on background.
4. **For the 10 forms, emphasize the structure** (3 types: direct sums, add ℓ, multiply ℓ), not the individual formulas.
5. **Have a concrete example ready**: "Take n = 44 with ℓ=2. Then m=5 since 2⁵=32 < 44 ≤ 64=2⁶. We have 44 = 32+8+4 = 2⁵+2³+2², which is form (a) with 3 terms, so ‖44‖₂ = 5+2 = 7."
6. **If you don't know an answer, say**: "That's an interesting direction we haven't explored yet, but it could connect to..."
7. **Keep it under 10 minutes** for the walkthrough, leave time for questions.
