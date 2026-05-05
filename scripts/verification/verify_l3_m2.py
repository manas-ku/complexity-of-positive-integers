"""
Verify Zhang's m+2 classification for l=3 (3-complexity)
"""

def compute_complexity_3(n, memo={}):
    """Compute 3-complexity of n using dynamic programming"""
    if n in memo:
        return memo[n]
    
    if n % 3 != 0:
        return float('inf')  # Not a multiple of 3
    
    if n == 3:
        memo[3] = 1
        return 1
    
    # Try all decompositions
    min_cost = float('inf')
    
    # Try multiplication: n = a * b
    for a in range(3, int(n**0.5) + 1, 3):
        if n % a == 0:
            b = n // a
            if b % 3 == 0:
                cost = compute_complexity_3(a, memo) + compute_complexity_3(b, memo)
                min_cost = min(min_cost, cost)
    
    # Try addition: n = a + b
    for a in range(3, n, 3):
        b = n - a
        if b % 3 == 0 and b >= 3:
            cost = compute_complexity_3(a, memo) + compute_complexity_3(b, memo)
            min_cost = min(min_cost, cost)
    
    memo[n] = min_cost
    return min_cost


def get_base3_decomposition(n):
    """Get powers of 3 in the sum representation (standard base-3 with digits 0,1,2)"""
    powers = []
    power = 0
    temp = n
    while temp > 0:
        digit = temp % 3
        if digit == 1:
            powers.append(power)
        elif digit == 2:
            powers.append(power)
            powers.append(power)
        temp = temp // 3
        power += 1
    return sorted(powers, reverse=True)


def classify_m2_form_l3(n, powers):
    """Classify which m+2 form this is for l=3
    
    NOTE: For l>=3, base-l representation can have repeated powers (coefficients 0 to l-1).
    Zhang's forms cover DISTINCT powers. We need additional forms for repeated powers.
    """
    if len(powers) == 0:
        return None
    
    m = powers[0]
    
    # Check if all powers are distinct
    if len(powers) != len(set(powers)):
        # Has repeated powers - this is a GENERALIZED form for l>=3
        # Count multiplicities
        from collections import Counter
        power_counts = Counter(powers)
        unique_powers = sorted(power_counts.keys(), reverse=True)
        
        # Form (a'): Generalized 3-term with possible repetitions
        # Examples: 3^m + 2*3^s (like 15 = 3^2 + 2*3^1)
        if len(unique_powers) == 2:
            return f"Form (a'): Generalized 2-distinct-power form (with repetitions)"
        
        # Form (b'): Generalized 4-term with possible repetitions
        if len(unique_powers) == 3:
            return f"Form (b'): Generalized 3-distinct-power form (with repetitions)"
        
        if len(unique_powers) == 4:
            return f"Form (b'): Generalized 4-distinct-power form (with repetitions)"
        
        return f"Generalized form with {len(unique_powers)} distinct powers (repeated)"
    
    # Original Zhang forms (DISTINCT powers only)
    
    # Form (a): 3^m + 3^s1 + 3^s2 where m > s1 > s2 >= 1
    if len(powers) == 3:
        if powers[0] > powers[1] > powers[2] >= 1:
            return f"Form (a): 3^{powers[0]} + 3^{powers[1]} + 3^{powers[2]} [DISTINCT]"
    
    # Form (b): 3^m + 3^s1 + 3^s2 + 3^s3 with balancing m + s3 = s1 + s2
    if len(powers) == 4:
        if powers[0] > powers[1] > powers[2] > powers[3] >= 2:
            if powers[0] + powers[3] == powers[1] + powers[2]:
                return f"Form (b): 3^{powers[0]} + 3^{powers[1]} + 3^{powers[2]} + 3^{powers[3]} (balanced) [DISTINCT]"
    
    # Form (c): 3^m + 3^(m-(l+1)) + 3^s + 3^(s-1) where m >= s + l + 1 >= 2l + 2
    # For l=3: 3^m + 3^(m-4) + 3^s + 3^(s-1) where m >= s + 4 >= 8
    if len(powers) == 4:
        if powers[1] == powers[0] - 4 and powers[3] == powers[2] - 1:
            if powers[0] >= powers[2] + 4 >= 8:
                return f"Form (c): 3^{powers[0]} + 3^{powers[1]} + 3^{powers[2]} + 3^{powers[3]} [DISTINCT]"
    
    # Form (d): 3^m + 3^(m-(l^2-1)) + 3^(m-l^2) + 3^(m-(l^2+1))
    # For l=3: 3^m + 3^(m-8) + 3^(m-9) + 3^(m-10) where m >= l^2 + l + 1 = 13
    if len(powers) == 4:
        if (powers[1] == powers[0] - 8 and 
            powers[2] == powers[0] - 9 and 
            powers[3] == powers[0] - 10 and
            powers[0] >= 13):
            return f"Form (d): 3^{powers[0]} + 3^{powers[1]} + 3^{powers[2]} + 3^{powers[3]} [DISTINCT]"
    
    return None


def main():
    print("=" * 70)
    print("Verifying Zhang's m+2 Classification for l=3")
    print("=" * 70)
    print()
    
    # Compute complexities for multiples of 3 up to 1000
    N_MAX = 1000
    
    print(f"Computing 3-complexity for all multiples of 3 up to {N_MAX}...")
    memo = {}
    
    for n in range(3, N_MAX + 1, 3):
        compute_complexity_3(n, memo)
    
    print(f"Done! Computed {len(memo)} values.")
    print()
    
    # Find all m+2 values and classify them
    print("Finding all m+2 values and classifying them:")
    print()
    
    m2_values = []
    
    for n in range(3, N_MAX + 1, 3):
        # Find m such that 3^m < n <= 3^(m+1)
        m = 0
        while 3**(m+1) < n:
            m += 1
        
        complexity = memo[n]
        
        if complexity == m + 2:
            powers = get_base3_decomposition(n)
            form = classify_m2_form_l3(n, powers)
            m2_values.append((n, m, complexity, powers, form))
    
    print(f"Found {len(m2_values)} values with complexity m+2")
    print()
    
    # Show first 20 examples
    print("First 20 examples:")
    print("-" * 70)
    for i, (n, m, comp, powers, form) in enumerate(m2_values[:20]):
        power_str = " + ".join([f"3^{p}" for p in powers])
        print(f"{i+1}. n={n:4d}, m={m}, ||n||_3={comp}, powers={powers}")
        print(f"   {power_str} = {n}")
        if form:
            print(f"   ✓ {form}")
        else:
            print(f"   ✗ UNCLASSIFIED")
        print()
    
    # Count classifications
    classified = sum(1 for _, _, _, _, form in m2_values if form is not None)
    unclassified = len(m2_values) - classified
    
    print("=" * 70)
    print(f"Classification Results:")
    print(f"  Total m+2 values: {len(m2_values)}")
    print(f"  Classified: {classified} ({100*classified/len(m2_values):.1f}%)")
    print(f"  Unclassified: {unclassified} ({100*unclassified/len(m2_values):.1f}%)")
    print("=" * 70)
    
    if unclassified > 0:
        print()
        print("UNCLASSIFIED VALUES:")
        for n, m, comp, powers, form in m2_values:
            if form is None:
                power_str = " + ".join([f"3^{p}" for p in powers])
                print(f"  n={n}, m={m}, powers={powers}")
                print(f"  {power_str} = {n}")


if __name__ == "__main__":
    main()
