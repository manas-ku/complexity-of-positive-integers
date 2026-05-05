# Complexity of Positive Integers

Master's Thesis by Manas (Enrollment No. 21323021)
Department of Mathematics, Indian Institute of Technology Roorkee

## What is Integer Complexity?

The integer complexity `‖n‖` of a positive integer `n` is the minimum number of 1's needed to represent `n` using only:
- Addition (+)
- Multiplication (×)
- Parentheses

### Examples
- `‖5‖ = 5` because `5 = (1+1)+(1+1)+1` uses five 1's
- `‖6‖ = 5` because `6 = (1+1)×(1+1+1)` uses five 1's
- `‖19‖ = 9` because `19 = 1+(1+1)(1+1+1)(1+1+1)` uses nine 1's

## ℓ-Complexity

This thesis generalizes integer complexity to ℓ-complexity, where the base unit is ℓ instead of 1:

- `‖ℓ‖_ℓ = 1`
- `‖n‖_ℓ = min{‖a‖_ℓ + ‖b‖_ℓ}` over `a+b=n` or `ab=n`

When ℓ=1, this reduces to standard integer complexity. When ℓ=2, this is Zhang's 2-complexity for even integers.

## Main Contributions

### Theoretical Results

1. **m+1 Classification for ℓ≥2**: Complete proof
   - `‖n‖_ℓ = m+1` iff `n = ℓ^(m+1)` or `n = ℓ^m + ℓ^t` for `1 ≤ t < m`

2. **m+2 Classification for ℓ≥3**: Complete proof with 5 families
   - (A) Digit-sum-three: `ℓ^m + ℓ^u + ℓ^v`
   - (B) Balanced four-term
   - (C) Coefficient form (ℓ≥5 only)
   - (D,E) Special ℓ=3 forms
   - **Key difference**: Binary gap forms (c),(d) from ℓ=2 do not survive for ℓ≥3

3. **m+3 Classification for ℓ=2,3,4,5**: Computationally verified
   - Distinct-power families (D-1 to D-8)
   - Repeated-power families (R-1 to R-9)
   - 100% coverage on tested ranges (N=3000 for ℓ=3,4,5)

### Algorithmic Results

1. **He's O(N log² N) all-targets algorithm**: Implemented in C++
   - Verified against OEIS A005245
   - Uses divide-and-conquer with (min,+)-convolution

2. **Extension to ℓ-complexity**: O(M log² M) where M = N/ℓ
   - Index remapping: work over slot indices k where n = k·ℓ
   - Larger ℓ → fewer slots → faster computation
   - Generated tables for ℓ ∈ {2,3,4,5,6,7,8,9,13,33,133} up to N=2×10^5
   - Extended to N=10^6 for ℓ ∈ {3,4,5,6}

3. **Subtraction variant**: Algorithm adaptation for `‖n‖^-` (allows subtraction)

## Project Structure

```
├── src/
│   ├── algorithms/           # C++ implementations
│   │   ├── integer_complexity_all.cpp      # Standard complexity (all-targets)
│   │   ├── integer_complexity_single.cpp   # Standard complexity (single-target)
│   │   └── l_complexity_all.cpp             # ℓ-complexity (all-targets)
│   └── l_complexity/        # ℓ-complexity implementations
│       ├── l_complexity_fast.cpp            # D&C algorithm
│       └── l_complexity_dump.cpp            # Naive reference
├── scripts/
│   ├── classification/      # Python scripts for form classification
│   └── verification/        # Python scripts to verify theorems
├── data/
│   └── dumps/               # Generated complexity tables
└── report/
    ├── final_thesis/        # Final thesis document
    │   ├── main.tex
    │   ├── chapters/        # Individual chapters
    │   └── references.bib
    └── poster/              # Presentation poster
```

## Building and Running

### Standard Complexity (All-Targets)

```bash
cd src/algorithms
g++ -std=c++17 -O3 -o integer_complexity_all integer_complexity_all.cpp
./integer_complexity_all <N>
```

### ℓ-Complexity (All-Targets)

```bash
cd src/l_complexity
g++ -std=c++17 -O3 -o l_complexity_fast l_complexity_fast.cpp
./l_complexity_fast <ℓ> <N>
```

### Verification Scripts

```bash
cd scripts/verification
python verify_m1_general.py
python verify_m2_general.py
python verify_m3_general.py
```

## References

- P. Zhang. "The 2-complexity of even positive integers." Integers 24 (2024), arXiv:2411.19364
- Q. He. "Improved algorithms for integer complexity." SOSA (2024), arXiv:2308.10301
- J. Arias de Reyna. "Complexity of natural numbers." Integers 24 (2024), arXiv:2402.08285

## License

Educational implementation for research purposes.
