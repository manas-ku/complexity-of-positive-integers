# Presentation Script (15 Minutes)

## Slide 1: Title (30 seconds)
**What to say:**
"Good morning/afternoon everyone. I'm Manas, and today I'll be presenting my thesis work on the Complexity of Positive Integers, focusing on both theoretical aspects and efficient algorithms. This work has been conducted under the supervision of Prof. Ram Krishna Pandey from July to November 2025, and I'll also discuss my plans for the next phase extending to April 2026."

---

## Slide 2: Problem Introduction (2 minutes)
**What to say:**
"Let me start with a simple question: Given any positive integer, what's the minimum number of 1's you need to express it using only addition and multiplication?

For example, to make 5, you could write it as 1+1+1+1+1, which uses 5 ones. But can you do better? No, because 5 is prime.

Now consider 6. You could write 1+1+1+1+1+1, using 6 ones. But there's a better way: (1+1) times (1+1+1), which only uses 5 ones. So the complexity of 6 is 5.

Here's a more interesting example: 19. The optimal expression is 1 + (1+1)(1+1+1)(1+1+1), which uses exactly 9 ones. Finding this optimal expression is non-trivial!

We denote the complexity of n as ||n||, which is the minimum number of 1's needed."

---

## Slide 3: Formal Definition (1.5 minutes)
**What to say:**
"Mathematically, we define complexity recursively. The complexity of 1 is obviously 1. For any integer n greater than 1, we compute it as the minimum over all possible ways to decompose n.

We can either add two smaller numbers a and b where a+b equals n, or multiply two factors a and b where ab equals n. For each decomposition, we add up the complexities of a and b, and take the minimum across all possibilities.

This simple recursive definition captures the entire problem, but computing it efficiently is challenging, especially for large n."

---

## Slide 4: Known Results & Bounds (2 minutes)
**What to say:**
"This problem was first introduced by Mahler and Popken in 1953. Since then, researchers have established several important results.

First, the complexity function grows logarithmically. Selfridge proved a lower bound: the complexity of n is at least 3 log base 3 of n. This bound is tight for powers of 3 - for example, 3 to the power m has complexity exactly 3m.

For upper bounds, Guy showed that complexity is at most 3 log base 2 of n by considering binary representations. This was later improved by Altman to 4.125 log base 3 of n. Cordwell and collaborators proved that for almost all integers, the complexity is at most 3.620 log base 3 of n.

Despite these bounds, one of the biggest open problems is this conjecture: Is the complexity of 2^a times 3^b equal to 2a plus 3b? This has been verified computationally for huge values, but no one has been able to prove it mathematically. It's a fascinating open problem!"

---

## Slide 5: Algorithmic Progress (1.5 minutes)
**What to say:**
"From a computational perspective, the naive dynamic programming approach has O(N squared) complexity for computing all values up to N.

Vivek and Shankar improved this to O(N to the 1.585) by observing that you don't need to check all additions - if one number is too large, it can't be optimal.

Cordwell and others pushed this further to O(N to the 1.223) using density-based arguments.

The breakthrough came in 2023 when He developed an algorithm with O(N log squared N) complexity - nearly optimal since you need at least O(N) time just to output all the values!

He's key innovation was using online min-plus convolution with divide-and-conquer and memoization. This is the algorithm I implemented.

He also developed a single-value algorithm with O(n to the 0.6154) complexity - the first sublinear algorithm for computing complexity of a single number."

---

## Slide 6: Generalized ℓ-Complexity (1.5 minutes)
**What to say:**
"Recently, Zhang introduced a natural generalization called ℓ-complexity. Instead of using 1's, you use ℓ's. So for 2-complexity, you're asking: what's the minimum number of 2's needed to express n using addition and multiplication?

When ℓ equals 1, this reduces to standard complexity. Zhang focused on ℓ equals 2 and provided complete classifications for even integers with 2-complexity equal to m+1 and m+2, where m is ceiling of log base 2 of n minus 1.

For the m+1 case, these are just sums of at most two powers of 2. The m+2 case is more intricate, involving four distinct structural forms including sums of three or four powers of 2 with specific constraints.

Importantly, the m+3 case remains completely open - this is one of the problems I'll be investigating computationally in my future work."

---

## Slide 7: Work Completed (3 minutes)
**What to say:**
"Now let me describe what I've accomplished from July to November 2025.

My main achievement is implementing He's Algorithm 1, which computes all complexity values up to N in O(N log squared N) time. This is actually the first complete, verified implementation of this algorithm.

The implementation has four key components:

First, batched factorization using a sieve-like algorithm that runs in O(N log N) time. This precomputes all the factors we'll need.

Second, a divide-and-conquer approach that recursively splits intervals and processes them.

Third, memoized online min-plus convolution - this is the heart of the algorithm. Instead of checking all additions independently, we process them in batches using convolution operations. Memoization ensures we never recompute the same pair.

Fourth, careful handling of edge cases and numerical stability issues that arise in practice.

To verify correctness, I tested against the OEIS sequence A005245, which contains known complexity values. I verified correctness for all values up to 100,000.

I also ran performance benchmarks that confirm the algorithm scales as O(N log squared N) in practice. This is a significant achievement because it means we can now compute complexity values for millions of integers efficiently."

---

## Slide 8: Performance Results (1 minute)
**What to say:**
"Here are some concrete performance numbers. For N equals 1000, the algorithm takes about 0.05 seconds. For 10,000, it takes 0.8 seconds - about 16 times longer. For 100,000, it takes 12.5 seconds - again about 15.6 times longer than the previous.

Theoretically, when you increase N by a factor of 10, the time should increase by about 10 times log squared of 10N over log squared of N, which is approximately 14 to 16 times. Our measurements match this perfectly!

This confirms that the implementation is not just correct, but also achieves the theoretical complexity bounds. It's practical for computing millions of values, which enables large-scale computational experiments."

---

## Slide 9: Current Extensions (2 minutes)
**What to say:**
"Looking ahead to December 2025 through April 2026, I have three main extensions planned.

First, I'll adapt the algorithm to compute ℓ-complexity for arbitrary ℓ greater than 1. This requires modifying the base cases, ensuring factorization only considers multiples of ℓ, and adjusting the convolution to respect the constraint that all intermediate values must be multiples of ℓ. The complexity will remain O(N log squared N).

Second, I'll investigate the m+3 case for 2-complexity. I'll systematically compute all structural forms achieving 2-complexity equal to m+3 for all n up to a million. While proving a complete classification theorem might be beyond the scope, documenting the patterns computationally will provide essential groundwork for future theoretical work. I expect to find several distinct forms, possibly including sums of five powers of 2 with specific spacing constraints.

Third, I'll explore a variant where subtraction is allowed as a third operation. This requires extending the convolution to handle both f of i equals f of j plus f of i minus j for standard addition, and f of i equals f of j plus f of j minus i when j is greater than i, representing i equals j minus the difference. This increases the convolution complexity but remains tractable. I'll analyze both theoretical and practical performance."

---

## Slide 10: Timeline (1 minute)
**What to say:**
"Here's my detailed timeline. From July to November 2025, I completed the implementation of He's Algorithm - this is done and verified.

In December, I'll work on the ℓ-complexity extension. January will focus on investigating the m+3 case. February is for exploring general ℓ-complexity theorems. March will be dedicated to the subtraction variant. April will involve final optimizations, comprehensive benchmarking, and report writing.

My deliverables will include open-source implementation with complete documentation, comprehensive databases of complexity values for various N and ℓ, detailed analysis of structural patterns observed computationally, and a final thesis presenting both theoretical insights and practical tools."

---

## Slide 11: Expected Contributions (1.5 minutes)
**What to say:**
"Let me summarize the expected contributions across three dimensions.

Theoretically, I expect to formulate specific conjectures about the m+3 structural classification, establish properties of general ℓ-complexity analogous to known results for ℓ equals 1 and 2, and derive bounds for complexity when subtraction is allowed.

Algorithmically, this will be the first efficient implementation for general ℓ-complexity, the first implementation of the subtraction variant, and will include various performance optimizations discovered through experimentation.

Computationally, I'll build databases that serve as resources for pattern recognition and hypothesis testing, verify existing conjectures over extended ranges, and potentially discover new structural forms.

The overall impact will be advancing both our theoretical understanding and computational capability in integer complexity research. The open-source nature of the implementation will enable other researchers to build upon this work."

---

## Slide 12: Conclusion (30 seconds)
**What to say:**
"To conclude, integer complexity is a fundamental problem in additive and multiplicative number theory. I've successfully implemented the state-of-the-art O(N log squared N) algorithm, verified its correctness, and demonstrated its practical efficiency.

My key achievement so far is providing the first complete implementation of He's Algorithm 1 with computational verification up to 100,000. Moving forward, I'll be extending this to ℓ-complexity, investigating the m+3 classification problem, and exploring the subtraction variant.

Thank you for your attention. I'm happy to answer any questions."

---

# TIMING BREAKDOWN
- Slide 1: 0:30
- Slide 2: 2:00 (Total: 2:30)
- Slide 3: 1:30 (Total: 4:00)
- Slide 4: 2:00 (Total: 6:00)
- Slide 5: 1:30 (Total: 7:30)
- Slide 6: 1:30 (Total: 9:00)
- Slide 7: 3:00 (Total: 12:00)
- Slide 8: 1:00 (Total: 13:00)
- Slide 9: 2:00 (Total: 15:00)
- Slide 10: 1:00 (Total: 16:00) - can compress if needed
- Slide 11: 1:30 (Total: 17:30) - can compress if needed
- Slide 12: 0:30 (Total: 18:00) - can compress if needed

**Note:** Slides 10-11 can be shortened or combined if you're running over time. Focus on slides 2-9 as they contain the core content.
