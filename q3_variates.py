# Assignment 1, Question 3
# Generating non-uniform random variates from a given stream of uniform numbers.
#
# Name: Aakash Chandra | Roll no: 102317242
#
# Run it with:  python q3_variates.py

import math
import random

# The stream of uniform random numbers given in the question
U = [0.20, 0.75, 0.40, 0.85, 0.15]

# ---------------------------------------------------------------
# Part (a): Inverse transform for Exponential, mean 5 (lambda = 0.2)
# ---------------------------------------------------------------
# CDF:      F(x) = 1 - exp(-lambda * x)
# Set F(X) = U and solve for X:
#           X = -(1 / lambda) * ln(1 - U)
print("PART (a) Exponential with mean 5")
rate = 0.2
for i in range(3):
    u = U[i]
    x = -(1 / rate) * math.log(1 - u)
    print("U(" + str(i + 1) + ") =", u, " -> inter-arrival time =", round(x, 4), "min")

# ---------------------------------------------------------------
# Part (b): Composition method
# ---------------------------------------------------------------
# 65% standard tickets: Uniform on [2, 6]
# 35% complex tickets : Exponential with mean 10
# Step 1: U(4) decides which type of ticket it is.
# Step 2: U(5) is used to generate the time for that type.
print()
print("PART (b) Composition method")
u_choose = U[3]    # U(4)
u_value = U[4]     # U(5)

if u_choose < 0.65:
    ticket_type = "standard"
    service = 2 + (6 - 2) * u_value
else:
    ticket_type = "complex"
    service = -10 * math.log(1 - u_value)

print("U(4) =", u_choose, "->", ticket_type, "ticket")
print("U(5) =", u_value, "-> service time =", round(service, 4), "min")

# ---------------------------------------------------------------
# Part (c): Acceptance-rejection for f(x) = 3 x^2 on [0, 1]
# ---------------------------------------------------------------
# Proposal g(x) = 1 on [0, 1].
# The ratio f(x)/g(x) = 3 x^2 is largest at x = 1, so c = 3.
# Accept Y when  U2 <= f(Y) / (c * g(Y))  =  3 Y^2 / 3  =  Y^2
print()
print("PART (c) Acceptance-rejection for f(x) = 3x^2")
c = 3

random.seed(1)          # fixed seed so the output is the same every time
trials = 0              # how many (Y, U) pairs we tried
accepted = 0            # how many pairs were accepted
sum_of_accepted = 0     # used to check that the mean is about 3/4

while accepted < 100000:
    y = random.random()         # candidate from g
    u = random.random()         # decides whether to accept
    trials = trials + 1
    if u <= y * y:              # accept with probability y^2
        accepted = accepted + 1
        sum_of_accepted = sum_of_accepted + y

acceptance_rate = accepted / trials
uniforms_used = 2 * trials      # every trial uses two uniform numbers
print("Bounding constant c =", c)
print("Theory: acceptance probability = 1/c =", round(1 / c, 4))
print("Simulated acceptance rate      =", round(acceptance_rate, 4))
print("Theory: uniforms per accepted variate = 2c =", 2 * c)
print("Simulated uniforms per accepted variate =", round(uniforms_used / accepted, 3))
print("Mean of accepted values =", round(sum_of_accepted / accepted, 4), "(theory: 0.75)")

