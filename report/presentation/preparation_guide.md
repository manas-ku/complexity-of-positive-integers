# Thesis Defense Preparation Guide

## What You MUST Study Before Tomorrow

### 1. **Core Concepts (CRITICAL)**

#### Integer Complexity Basics
- **Definition**: Memorize the recursive formula perfectly
- **Examples**: Be able to compute ||n|| for small values (n ≤ 20) on the spot
- **Key values to remember**:
  - ||1|| = 1
  - ||2|| = 2
  - ||3|| = 3
  - ||4|| = 4
  - ||5|| = 5
  - ||6|| = 5 (important: first non-prime where multiplication helps!)
  - ||7|| = 6
  - ||8|| = 6
  - ||9|| = 6
  - ||10|| = 7

#### Bounds (MUST KNOW)
- **Lower bound**: ||n|| ≥ 3 log₃ n (Selfridge)
- **Upper bound**: ||n|| ≤ 3 log₂ n (Guy)
- **Improved**: ||n|| ≤ 4.125 log₃ n (Altman)
- **For almost all n**: ||n|| ≤ 3.620 log₃ n (Cordwell et al.)
- **Why 3?** Because 3 = 1+1+1 is the "most efficient" small number

### 2. **He's Algorithm (YOUR MAIN WORK)**

#### Key Ideas You Must Explain
1. **Why is naive DP O(N²)?**
   - For each n, check O(n) additions and O(τ(n)) multiplications
   - Finding divisors takes O(√n)
   - Total: O(N²)

2. **What's the key innovation in He's algorithm?**
   - **Batch processing** using divide-and-conquer
   - **Online (min,+)-convolution** instead of checking additions individually
   - **Memoization** ensures each pair (i,j) processed only once

3. **Why O(N log² N)?**
   - Divide-and-conquer creates O(log N) levels
   - At each level, convolution takes O(N log N)
   - Total: O(N log² N)

4. **What is (min,+)-convolution?**
   - Standard convolution: (f * g)[k] = Σ f[i]·g[k-i]
   - (min,+)-convolution: (f ⊕ g)[k] = min{f[i] + g[k-i]}
   - Used to compute all f[i+j] = f[i] + f[j] efficiently

### 3. **ℓ-Complexity (Zhang's Work)**

#### Must Know
- **Definition**: Use ℓ instead of 1
- **When ℓ=1**: Standard complexity
- **When ℓ=2**: 2-complexity (even integers only)
- **m = ⌈log₂ n⌉ - 1**

#### Zhang's Results for ℓ=2
- **m+1 case**: n = 2^(m+1) or n = 2^m + 2^t
- **m+2 case**: Four structural forms (know at least 2):
  1. Sums of three powers of 2
  2. Sums of four powers with balanced exponents
- **m+3 case**: OPEN - this is what you'll investigate!

### 4. **Your Implementation Details**

#### What You Actually Did
- Implemented He's Algorithm 1 (all-targets)
- Language: C++ (mention this if asked)
- Verified against OEIS A005245
- Tested up to N = 10⁵
- Measured performance: matches O(N log² N)

#### Be Ready to Explain
- **Batched factorization**: How did you compute all divisors efficiently?
  - Used sieve-like approach
  - For each d, mark all multiples d, 2d, 3d, ...
  - O(N log N) total

- **Edge cases**: What special handling was needed?
  - Small values (n ≤ 10): base cases
  - Powers of 2 and 3: known formulas
  - Numerical overflow: use appropriate data types

---

## Expected Questions & How to Answer

### EASY Questions (High Probability)

**Q1: "What is integer complexity in simple terms?"**
**A:** "It's the minimum number of 1's needed to build a number using only addition and multiplication. For example, 6 = (1+1)×(1+1+1) uses 5 ones, so ||6|| = 5."

**Q2: "Why is this problem interesting?"**
**A:** "It connects additive and multiplicative properties of integers in a fundamental way. It's also computationally challenging - even though the definition is simple, computing it efficiently requires sophisticated algorithms. Plus, there are major open conjectures that have resisted proof for decades."

**Q3: "What did you implement?"**
**A:** "I implemented He's 2023 algorithm that computes all complexity values up to N in O(N log² N) time. This was the first complete, verified implementation of this algorithm. I tested it up to N = 100,000 and verified correctness against known values."

**Q4: "How did you verify correctness?"**
**A:** "I compared my results against the OEIS sequence A005245, which contains known complexity values. All values matched perfectly up to N = 100,000. I also verified specific known results like ||3^m|| = 3m and ||2^m|| = 2m."

**Q5: "What will you do next?"**
**A:** "Three main directions: First, extend the algorithm to ℓ-complexity for arbitrary ℓ. Second, investigate the m+3 case for 2-complexity to find structural patterns. Third, explore a variant where subtraction is allowed as a third operation."

### MEDIUM Questions (Moderate Probability)

**Q6: "Why is the lower bound 3 log₃ n?"**
**A:** "Any expression using k ones can produce at most 3^k through optimal use of operations. To see why, note that 3 = 1+1+1 is the most efficient small number. So if ||n|| = k, then n ≤ 3^k, which gives k ≥ log₃ n. The factor of 3 comes from the fact that we need 3 ones to make 3."

**Q7: "What's the difference between your work and He's paper?"**
**A:** "He's paper presented the theoretical algorithm and complexity analysis. My work provides the first complete implementation with all the practical details: batched factorization, memoization data structures, edge case handling, and comprehensive testing. I also verified the theoretical complexity bounds experimentally."

**Q8: "How does (min,+)-convolution help?"**
**A:** "Instead of checking all additions f[i] + f[n-i] for each n separately, which takes O(N²) total, we use convolution to compute all possible sums f[i] + f[j] in batches. With divide-and-conquer and memoization, this reduces the complexity to O(N log² N)."

**Q9: "What are the challenges in extending to ℓ-complexity?"**
**A:** "Three main challenges: First, base cases change - we start with ||ℓ||_ℓ = 1 instead of ||1||_1 = 1. Second, factorization must only consider multiples of ℓ. Third, the convolution must ensure all intermediate values are multiples of ℓ. But the overall structure remains the same, so complexity stays O(N log² N)."

**Q10: "Why investigate the m+3 case?"**
**A:** "Zhang completely classified the m+1 and m+2 cases, but m+3 is open. By computing all structural forms for m+3 up to large N, I can identify patterns that might lead to a classification theorem. Even if I can't prove it, documenting the patterns provides groundwork for future theoretical work."

### HARD Questions (Lower Probability, but be prepared!)

**Q11: "Can you prove the lower bound ||n|| ≥ 3 log₃ n?"**
**A:** "Yes. Consider any expression for n using k ones. The maximum value we can achieve is 3^k. Here's why: Starting with k ones, we can group them optimally as (1+1+1) = 3, then multiply these 3's together. This gives 3^(k/3). More generally, any expression with k ones produces at most 3^k. So if ||n|| = k, then n ≤ 3^k, giving k ≥ log₃ n. The factor of 3 comes from needing 3 ones to make 3."

**Q12: "Why is ||2^a · 3^b|| = 2a + 3b conjectured but not proven?"**
**A:** "The conjecture says the optimal way to build 2^a · 3^b is to build 2^a and 3^b separately, then multiply. We know ||2^a|| = 2a and ||3^b|| = 3b, so this gives 2a + 3b. The challenge is proving there's no better way using mixed additions and multiplications. It's been verified computationally for huge values, but a general proof has been elusive."

**Q13: "What's the space complexity of your implementation?"**
**A:** "O(N) for storing all complexity values. The memoization table for convolution also uses O(N) space in the worst case. The batched factorization requires O(N log N) space to store all divisors. Overall, space complexity is O(N log N), which is acceptable."

**Q14: "How would subtraction change the complexity?"**
**A:** "Allowing subtraction could potentially reduce complexity for some numbers. For example, 7 = 8 - 1 = 2³ - 1 might be expressible more efficiently. The algorithm needs to handle both f[i] = f[j] + f[i-j] (addition) and f[i] = f[j] + f[j-i] (subtraction when j > i). This increases the convolution complexity, but the overall approach remains similar. The interesting question is: how much does subtraction actually help?"

**Q15: "What if we allow division?"**
**A:** "Division is actually redundant! If we can express n as a/b, we can also express it as a × (1/b). But 1/b requires building b first, then taking reciprocal, which doesn't reduce the number of 1's needed. So division doesn't help in this problem."

### TRICKY/CONCEPTUAL Questions

**Q16: "Why is this problem hard if the definition is so simple?"**
**A:** "The recursive definition has exponentially many possibilities to check. For each n, we need to consider all ways to decompose it as a sum or product. The challenge is avoiding redundant computation and finding the global optimum efficiently. That's why naive approaches are O(N²) and sophisticated algorithms like He's are needed to achieve near-optimal O(N log² N)."

**Q17: "What's the practical application of this?"**
**A:** "While this is primarily a theoretical problem in number theory, it has connections to: (1) Computational complexity theory - understanding the cost of arithmetic operations, (2) Cryptography - some cryptographic schemes rely on the difficulty of certain arithmetic problems, (3) Algorithm design - the techniques used (divide-and-conquer, convolution, memoization) are broadly applicable."

**Q18: "How confident are you that your implementation is correct?"**
**A:** "Very confident. I verified against OEIS A005245 for all values up to 100,000 with 100% match. I also verified specific theoretical results like ||3^m|| = 3m and ||2^m|| = 2m. The performance benchmarks match the theoretical O(N log² N) complexity. Multiple independent checks all confirm correctness."

**Q19: "What was the hardest part of the implementation?"**
**A:** "The memoized online convolution. Understanding how to structure the divide-and-conquer recursion so that memoization is effective was challenging. Also, handling edge cases and ensuring numerical stability required careful attention. The batched factorization was relatively straightforward, but getting the convolution right took significant effort."

**Q20: "If you had more time, what would you explore?"**
**A:** "Beyond the planned extensions, I'd be interested in: (1) Parallel implementation to handle even larger N, (2) Investigating complexity over other algebraic structures, (3) Exploring connections to other number-theoretic functions, (4) Attempting to prove some of the smaller open conjectures using computational evidence."

---

## Technical Details to Remember

### Complexity Values (Memorize these!)
```
n:    1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20
||n||: 1  2  3  4  5  5  6  6  6  7  8  7  8  8  8  8  9  8  9  9
```

### Key Formulas
- ||2^m|| = 2m (conjectured, verified computationally)
- ||3^m|| = 3m (proven)
- ||2^a · 3^b|| = 2a + 3b (conjectured)
- ||p|| = p for prime p

### Algorithm Complexities
- Naive DP: O(N²)
- Vivek & Shankar: O(N^1.585)
- Cordwell et al.: O(N^1.223)
- He (all-targets): O(N log² N)
- He (single-value): O(n^0.6154)

### Your Performance Data
- N = 10³: ~0.05 sec
- N = 10⁴: ~0.8 sec
- N = 10⁵: ~12.5 sec
- Scaling factor: ~15-16× per 10× increase (matches theory!)

---

## What Work You Need to Do (Before Tomorrow)

### CRITICAL (Do Tonight!)
1. **Practice the presentation** at least 3 times
   - Time yourself - aim for 14-15 minutes
   - Practice transitions between slides
   - Memorize the opening and closing

2. **Review the three key papers**:
   - He (2023): Algorithm details, complexity analysis
   - Zhang (2024): ℓ-complexity, m+1 and m+2 results
   - Arias de Reyna (2024): Bounds and conjectures

3. **Prepare to show code** (if asked):
   - Have your implementation ready to show
   - Know where the key functions are
   - Be able to explain the main loop

4. **Memorize key numbers**:
   - Complexity values for n = 1 to 20
   - Performance benchmarks
   - Timeline dates

### IMPORTANT (If Time Permits)
1. **Prepare backup slides** (optional):
   - Detailed algorithm pseudocode
   - More performance graphs
   - Example computations

2. **Think about failure cases**:
   - What if someone asks about something you don't know?
   - Answer: "That's an interesting question. I haven't explored that specific aspect yet, but it would be worth investigating in future work."

3. **Practice answering questions**:
   - Have a friend/colleague ask you random questions
   - Practice staying calm and thinking before answering

### NICE TO HAVE (If Extra Time)
1. Compile the presentation to PDF as backup
2. Test the presentation on the actual computer you'll use
3. Prepare a demo of your code running (optional)

---

## Presentation Tips

### DO:
- ✅ Speak clearly and at moderate pace
- ✅ Make eye contact with audience
- ✅ Use the pointer to highlight important parts
- ✅ Pause after each slide to let information sink in
- ✅ Show enthusiasm for your work
- ✅ If you don't know an answer, say "I don't know, but I can look into it"

### DON'T:
- ❌ Rush through slides
- ❌ Read directly from slides
- ❌ Turn your back to audience
- ❌ Apologize for things ("Sorry, this slide is messy")
- ❌ Make up answers if you don't know
- ❌ Go over time

### If You Get Stuck:
1. Take a breath
2. Say "Let me think about that for a moment"
3. Rephrase the question to buy time
4. If still stuck: "That's a great question. I'd need to think more carefully about that."

---

## Final Checklist (Tomorrow Morning)

- [ ] Presentation file on USB drive AND laptop
- [ ] PDF backup of presentation
- [ ] Laptop charger
- [ ] Water bottle
- [ ] Arrive 15 minutes early
- [ ] Test presentation on actual computer
- [ ] Take a deep breath and relax!

---

## Remember:
You've done solid work. You implemented a complex algorithm, verified it thoroughly, and have clear plans for future work. Be confident in what you've accomplished. You know this material better than anyone in the room!

**Good luck! You've got this! 🚀**
