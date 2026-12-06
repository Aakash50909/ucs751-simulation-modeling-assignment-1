# Assignment 1, Question 2
# Linear Congruential Generator X(n+1) = (9 * X(n) + 5) mod 16, seed X(0) = 3
# Checks: Hull-Dobell theorem, first 8 random numbers, KS test, RANDU demo.
#
# Name: Aakash Chandra | Roll no: 102317242
#
# Run it with:  python q2_lcg_ks.py

a = 9      # multiplier
c = 5      # increment
m = 16     # modulus
seed = 3   # X(0)


# ---------------------------------------------------------------
# Small helper functions
# ---------------------------------------------------------------
def gcd(x, y):
    # Euclid's algorithm for the greatest common divisor
    while y != 0:
        x, y = y, x % y
    return x


def prime_factors(n):
    # Returns the list of distinct prime factors of n
    factors = []
    d = 2
    while n > 1:
        if n % d == 0:
            factors.append(d)
            while n % d == 0:
                n = n // d
        d = d + 1
    return factors


# ---------------------------------------------------------------
# Part (a): Hull-Dobell theorem (3 conditions for a full period m)
# ---------------------------------------------------------------
print("PART (a) Hull-Dobell checks")

# Condition 1: c and m are relatively prime, i.e. gcd(c, m) = 1
cond1 = (gcd(c, m) == 1)
print("1) gcd(c, m) = gcd(", c, ",", m, ") =", gcd(c, m), "->", cond1)

# Condition 2: a - 1 is divisible by EVERY prime factor of m
cond2 = True
for p in prime_factors(m):
    ok = ((a - 1) % p == 0)
    print("2) prime factor", p, "of m divides a - 1 =", a - 1, "->", ok)
    if not ok:
        cond2 = False

# Condition 3: if 4 divides m, then 4 must divide a - 1
if m % 4 == 0:
    cond3 = ((a - 1) % 4 == 0)
    print("3) 4 divides m, and 4 divides a - 1 =", a - 1, "->", cond3)
else:
    cond3 = True
    print("3) 4 does not divide m, so this condition is automatically true")

print("Full period?", cond1 and cond2 and cond3)

# Double check by brute force: count how many steps until we return to the seed
x = seed
steps = 0
while True:
    x = (a * x + c) % m
    steps = steps + 1
    if x == seed:
        break
print("Brute force period length =", steps)

# ---------------------------------------------------------------
# Part (b): first 8 random numbers
# ---------------------------------------------------------------
print()
print("PART (b) First 8 numbers")
x = seed
X_values = []
R_values = []
for n in range(1, 9):
    x = (a * x + c) % m
    X_values.append(x)
    R_values.append(round(x / m, 4))
    print("X(" + str(n) + ") =", x, "  R(" + str(n) + ") =", x, "/ 16 =", round(x / m, 4))

# ---------------------------------------------------------------
# Part (c): Kolmogorov-Smirnov test on R(1)...R(5)
# ---------------------------------------------------------------
print()
print("PART (c) KS test on the first 5 numbers")
sample = R_values[0:5]
sample.sort()
N = len(sample)
print("Sorted sample:", sample)

D_plus = 0
D_minus = 0
for i in range(1, N + 1):
    r = sample[i - 1]
    d_plus_i = i / N - r            # how far the ECDF is above the uniform line
    d_minus_i = r - (i - 1) / N     # how far the ECDF is below the uniform line
    print("i =", i, " i/N - R(i) =", round(d_plus_i, 4), "  R(i) - (i-1)/N =", round(d_minus_i, 4))
    if d_plus_i > D_plus:
        D_plus = d_plus_i
    if d_minus_i > D_minus:
        D_minus = d_minus_i

D = max(D_plus, D_minus)
critical = 0.565    # given in the question for alpha = 0.05, N = 5
print("D+ =", round(D_plus, 4), " D- =", round(D_minus, 4), " D =", round(D, 4))
print("Critical value =", critical)
if D < critical:
    print("D < critical value, so we FAIL TO REJECT H0 (uniformity)")
else:
    print("D >= critical value, so we REJECT H0")

# ---------------------------------------------------------------
# Part (d): the RANDU generator and its hidden planes
# ---------------------------------------------------------------
print()
print("PART (d) RANDU demo: X(n+1) = 65539 * X(n) mod 2^31")
modulus = 2 ** 31
x = 1
randu = []
for i in range(12):
    x = (65539 * x) % modulus
    randu.append(x)

# Because 65539 = 2^16 + 3, squaring gives the exact relation
#     X(n+2) = 6 * X(n+1) - 9 * X(n)   (mod 2^31)
# so every consecutive triple of numbers lies on a small set of planes.
all_true = True
for k in range(len(randu) - 2):
    predicted = (6 * randu[k + 1] - 9 * randu[k]) % modulus
    if predicted != randu[k + 2]:
        all_true = False
print("X(n+2) = 6*X(n+1) - 9*X(n) mod 2^31 holds for every triple checked:", all_true)
print("So 3-D points (U(n), U(n+1), U(n+2)) fall on only 15 planes, even though")
print("each single number looks perfectly uniform in a 1-D test.")

