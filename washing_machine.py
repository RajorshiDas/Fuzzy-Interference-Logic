# --------------------------------------------
# FUZZY WASHING MACHINE CONTROLLER
# --------------------------------------------
# Inputs:
#   Dirtiness (0 - 10)
#   Load Size (0 - 10)
# Output:
#   Wash Time (0 - 60 minutes)
# --------------------------------------------


# -------------------------------
# 1. TRIANGULAR MEMBERSHIP FUNCTION
# -------------------------------
def triangular(x, a, b, c):
    """
    a = left point
    b = peak point
    c = right point
    """
    if x <= a or x >= c:
        return 0
    elif x == b:
        return 1
    elif x < b:
        return (x - a) / (b - a)
    else:
        return (c - x) / (c - b)


# -------------------------------
# 2. FUZZIFICATION FUNCTIONS
# -------------------------------

def fuzzify_dirtiness(x):
    return {
        "low": triangular(x, 0, 0, 5),
        "medium": triangular(x, 0, 5, 10),
        "high": triangular(x, 5, 10, 10)
    }

def fuzzify_load(x):
    return {
        "small": triangular(x, 0, 0, 5),
        "medium": triangular(x, 0, 5, 10),
        "large": triangular(x, 5, 10, 10)
    }


# -------------------------------
# 3. RULE BASE (Mamdani - MIN for AND)
# -------------------------------

def apply_rules(dirt, load):
    
    rules = []

    # Rule 1
    rules.append(min(dirt["low"], load["small"]))      # Short
    
    # Rule 2
    rules.append(min(dirt["low"], load["medium"]))     # Short
    
    # Rule 3
    rules.append(min(dirt["low"], load["large"]))      # Medium
    
    # Rule 4
    rules.append(min(dirt["medium"], load["small"]))   # Medium
    
    # Rule 5
    rules.append(min(dirt["medium"], load["medium"]))  # Medium
    
    # Rule 6
    rules.append(min(dirt["medium"], load["large"]))   # Long
    
    # Rule 7
    rules.append(min(dirt["high"], load["small"]))     # Long
    
    # Rule 8
    rules.append(min(dirt["high"], load["medium"]))    # Long
    
    # Rule 9
    rules.append(min(dirt["high"], load["large"]))     # Long

    return rules


# -------------------------------
# 4. AGGREGATION OF OUTPUTS
# -------------------------------

def aggregate_output(rules):
    
    # Short = max(rule1, rule2)
    short_strength = max(rules[0], rules[1])

    # Medium = max(rule3, rule4, rule5)
    medium_strength = max(rules[2], rules[3], rules[4])

    # Long = max(rule6, rule7, rule8, rule9)
    long_strength = max(rules[5], rules[6], rules[7], rules[8])

    return short_strength, medium_strength, long_strength


# -------------------------------
# 5. DEFUZZIFICATION (CENTROID METHOD)
# -------------------------------

def defuzzify(short_s, medium_s, long_s):
    
    numerator = 0
    denominator = 0

    # Loop through wash time from 0 to 60 minutes
    for x in range(0, 61):
        
        # Output membership functions
        short_mu = min(short_s, triangular(x, 0, 0, 30))
        medium_mu = min(medium_s, triangular(x, 15, 30, 45))
        long_mu = min(long_s, triangular(x, 30, 60, 60))

        # Aggregation (MAX)
        final_mu = max(short_mu, medium_mu, long_mu)

        numerator += x * final_mu
        denominator += final_mu

    if denominator == 0:
        return 0

    return numerator / denominator


# -------------------------------
# 6. MAIN FUNCTION
# -------------------------------

def fuzzy_washing_machine(dirt_input, load_input):

    print("\n--- FUZZIFICATION ---")
    dirt = fuzzify_dirtiness(dirt_input)
    load = fuzzify_load(load_input)

    print("Dirtiness memberships:", dirt)
    print("Load memberships:", load)

    print("\n--- APPLYING RULES ---")
    rules = apply_rules(dirt, load)

    print("Rule strengths:", rules)

    print("\n--- AGGREGATION ---")
    short_s, medium_s, long_s = aggregate_output(rules)

    print("Short strength:", short_s)
    print("Medium strength:", medium_s)
    print("Long strength:", long_s)

    print("\n--- DEFUZZIFICATION ---")
    wash_time = defuzzify(short_s, medium_s, long_s)

    print("Final Wash Time:", wash_time, "minutes")

    return wash_time


# -------------------------------
# 7. TESTING (5 CASES)
# -------------------------------

print("Case 1")
fuzzy_washing_machine(2, 2)

print("\nCase 2")
fuzzy_washing_machine(4, 6)

print("\nCase 3")
fuzzy_washing_machine(8, 3)

print("\nCase 4")
fuzzy_washing_machine(6, 9)

print("\nCase 5")
fuzzy_washing_machine(1, 8)
