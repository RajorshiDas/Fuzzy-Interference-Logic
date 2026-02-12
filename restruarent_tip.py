# ==========================================================
# FUZZY LOGIC TIP CALCULATOR USING COG (CENTER OF GRAVITY)
# ==========================================================
#
# This program calculates restaurant tip percentage
# using Fuzzy Logic (Mamdani method).
#
# Steps:
# 1. Take crisp inputs (service and food quality)
# 2. Convert them into fuzzy values (Fuzzification)
# 3. Apply fuzzy rules
# 4. Combine the outputs (Aggregation)
# 5. Find final crisp value using COG (Defuzzification)
# ==========================================================



# ==========================================================
# STEP 1: DEFINE MEMBERSHIP FUNCTIONS
# ==========================================================

# Triangular Membership Function
# a = left point (membership = 0)
# b = peak point (membership = 1)
# c = right point (membership = 0)

def triangular(x, a, b, c):

    # If x is outside triangle
    if x <= a or x >= c:
        return 0

    # Rising edge (from a to b)
    elif a < x <= b:
        return (x - a) / (b - a)

    # Falling edge (from b to c)
    elif b < x < c:
        return (c - x) / (c - b)



# Trapezoidal Membership Function
# a = start point
# b = start of flat top
# c = end of flat top
# d = end point

def trapezoidal(x, a, b, c, d):

    # Outside trapezoid
    if x <= a or x >= d:
        return 0

    # Rising slope
    elif a < x <= b:
        return (x - a) / (b - a)

    # Flat top (fully belongs)
    elif b < x <= c:
        return 1

    # Falling slope
    elif c < x < d:
        return (d - x) / (d - c)



# ==========================================================
# STEP 2: TAKE INPUT FROM USER
# ==========================================================

service = float(input("Enter service quality (0-10): "))
food = float(input("Enter food quality (0-10): "))



# ==========================================================
# STEP 3: FUZZIFICATION
# Convert crisp input into fuzzy membership degrees
# ==========================================================

# Service fuzzy sets
service_poor = trapezoidal(service, 0, 0, 2, 4)
service_good = triangular(service, 2, 5, 8)
service_excellent = trapezoidal(service, 6, 8, 10, 10)

# Food fuzzy sets
food_bad = trapezoidal(food, 0, 0, 3, 7)
food_delicious = trapezoidal(food, 3, 7, 10, 10)

print("\n--- FUZZIFICATION ---")
print("Service is Poor by:", service_poor)
print("Service is Good by:", service_good)
print("Service is Excellent by:", service_excellent)
print("Food is Bad by:", food_bad)
print("Food is Delicious by:", food_delicious)



# ==========================================================
# STEP 4: APPLY FUZZY RULES
# ==========================================================
#
# Rule 1: IF service is Poor OR food is Bad
#         THEN tip is Cheap
#
# Rule 2: IF service is Good
#         THEN tip is Average
#
# Rule 3: IF service is Excellent OR food is Delicious
#         THEN tip is Generous
#
# OR operator = max()
# AND operator = min()

rule_cheap = max(service_poor, food_bad)
rule_average = service_good
rule_generous = max(service_excellent, food_delicious)

print("\n--- RULE STRENGTHS ---")
print("Cheap Tip Strength:", rule_cheap)
print("Average Tip Strength:", rule_average)
print("Generous Tip Strength:", rule_generous)



# ==========================================================
# STEP 5: DEFUZZIFICATION USING COG
# ==========================================================
#
# COG Formula:
#     COG = Σ(x * μ(x)) / Σ(μ(x))
#
# x = tip value (5 to 25)
# μ(x) = membership value after aggregation
#
# This finds the balance point of the fuzzy area.
# ==========================================================

numerator = 0      # Σ(x * μ(x))
denominator = 0    # Σ(μ(x))

for tip in range(5, 26):   # checking all possible tip values

    # Define tip membership functions
    tip_cheap = trapezoidal(tip, 5, 5, 10, 13)
    tip_average = triangular(tip, 10, 15, 20)
    tip_generous = trapezoidal(tip, 17, 20, 25, 25)

    # Apply rule strengths (clipping)
    tip_cheap = min(rule_cheap, tip_cheap)
    tip_average = min(rule_average, tip_average)
    tip_generous = min(rule_generous, tip_generous)

    # Combine outputs (aggregation using max)
    final_membership = max(tip_cheap, tip_average, tip_generous)

    # Add to centroid calculation
    numerator += tip * final_membership
    denominator += final_membership


# Calculate final crisp tip
if denominator != 0:
    final_tip = numerator / denominator
else:
    final_tip = 0



# ==========================================================
# FINAL RESULT
# ==========================================================

print("\n=================================")
print("Final Tip using COG =", final_tip, "%")
print("=================================")
