# Assignment 1, Question 5
# (a) Number of runs needed for a given precision
# (c) PERT merge-event bias demo, and Common Random Numbers (CRN) demo
#
# Name: Aakash Chandra | Roll no: 102317242
#
# Run it with:  python q5_design.py

import math
import random

# ===============================================================
# PART (a): how many runs do we need?
# ===============================================================
print("PART (a) Run length")
pilot_runs = 40
pilot_std = 620      # sample standard deviation s (in rupees)
error = 80           # we want the mean within +/- 80 rupees
z = 1.96             # z value for 95% confidence

# Formula: half-width = z * s / sqrt(n)  <=  error
# Solve for n:  n >= (z * s / error)^2
n_exact = (z * pilot_std / error) ** 2
n_needed = math.ceil(n_exact)     # always round UP
print("n = (z * s / e)^2 = (", z, "*", pilot_std, "/", error, ")^2 =", round(n_exact, 3))
print("Total runs needed =", n_needed)
print("Extra runs beyond the pilot =", n_needed - pilot_runs)

# Square-root law: the half-width shrinks like 1/sqrt(n).
print()
print("Square-root law: half-width of the 95% interval for different n")
for n in [40, 100, 231, 924]:
    half_width = z * pilot_std / math.sqrt(n)
    print("  n =", n, " half-width = +/-", round(half_width, 1))
print("Going from 231 to 924 runs (4 times as many) halves the error.")

# ===============================================================
# PART (c) first idea: PERT merge-event bias
# ===============================================================
# Two activities A and B run in PARALLEL and both must finish before the
# project can continue. Each one takes Uniform(4, 8) days.
#   PERT view  : expected A = 6, expected B = 6, so the merge time is max(6, 6) = 6
#   Reality    : the merge time is max(A, B), and E[max(A, B)] is bigger than 6
print()
print("PART (c) PERT merge-event bias")
random.seed(7)
runs = 100000
total_of_max = 0
for i in range(runs):
    time_A = random.uniform(4, 8)
    time_B = random.uniform(4, 8)
    merge_time = max(time_A, time_B)     # the merge waits for the slower path
    total_of_max = total_of_max + merge_time

monte_carlo_mean = total_of_max / runs
pert_estimate = max(6, 6)
print("PERT estimate (max of the means) :", pert_estimate, "days")
print("Monte Carlo E[max(A, B)]         :", round(monte_carlo_mean, 3), "days")
print("Exact value is 4 + 4 * 2/3       :", round(4 + 4 * 2 / 3, 3), "days")
print("PERT is too optimistic by about", round(monte_carlo_mean - pert_estimate, 2), "days")

# ===============================================================
# PART (c) second idea: Common Random Numbers for two (s, S) policies
# ===============================================================
# A tiny inventory simulation. In an (s, S) policy, when the stock drops to
# s or below we order enough to bring it back up to S.
# Two sources of randomness: daily demand and the lead time of each order.


def run_inventory(s, S, demand_rng, lead_rng, days=60):
    """Returns the total cost of one run of an (s, S) policy.
    demand_rng and lead_rng are the random number generators used for
    demand and lead time. They can be the same object or different ones."""
    inventory = S
    order_quantity = 0       # units on order (0 means no order is pending)
    order_arrives_on = 0     # day on which the pending order arrives
    total_cost = 0

    for day in range(1, days + 1):
        # 1) deliver the order if it is due today
        if order_quantity > 0 and day >= order_arrives_on:
            inventory = inventory + order_quantity
            order_quantity = 0

        # 2) today's demand (a random whole number from 0 to 6)
        demand = demand_rng.randint(0, 6)
        if demand <= inventory:
            inventory = inventory - demand
            shortage = 0
        else:
            shortage = demand - inventory
            inventory = 0

        # 3) costs: holding 1 per unit per day, shortage 10 per unit
        total_cost = total_cost + 1 * inventory + 10 * shortage

        # 4) place an order if stock is low and nothing is already on order
        if inventory <= s and order_quantity == 0:
            order_quantity = S - inventory
            lead_time = lead_rng.randint(1, 4)     # random lead time 1 to 4 days
            order_arrives_on = day + lead_time
            total_cost = total_cost + 20           # fixed ordering cost

    return total_cost


def sample_variance(values):
    mean = sum(values) / len(values)
    total = 0
    for v in values:
        total = total + (v - mean) ** 2
    return total / (len(values) - 1)


# Policy 1 = (s, S) = (6, 20)    Policy 2 = (s, S) = (10, 20)
replications = 500
diff_independent = []
diff_shared_stream = []
diff_dedicated_streams = []

for r in range(replications):
    # (1) INDEPENDENT: each policy gets its own completely different random numbers
    cost1 = run_inventory(6, 20, random.Random(r), random.Random(r + 100000))
    cost2 = run_inventory(10, 20, random.Random(r + 500000), random.Random(r + 600000))
    diff_independent.append(cost1 - cost2)

    # (2) SAME SEED BUT ONE SHARED STREAM for demand and lead time.
    # Both policies start from the same seed, but because they place orders on
    # different days they use up numbers from the stream at different times.
    # After the first order the two runs are no longer seeing the same demands.
    one_stream_1 = random.Random(r)
    one_stream_2 = random.Random(r)
    cost1 = run_inventory(6, 20, one_stream_1, one_stream_1)
    cost2 = run_inventory(10, 20, one_stream_2, one_stream_2)
    diff_shared_stream.append(cost1 - cost2)

    # (3) CRN WITH DEDICATED STREAMS: one stream for demand, another for lead
    # times. Day n gets the same demand in both policies, and order n gets the
    # same lead time in both policies. Only the policy differs.
    cost1 = run_inventory(6, 20, random.Random(r), random.Random(r + 100000))
    cost2 = run_inventory(10, 20, random.Random(r), random.Random(r + 100000))
    diff_dedicated_streams.append(cost1 - cost2)

print()
print("Variance of (cost of policy 1 - cost of policy 2) over", replications, "replications")
print("  Independent random numbers      :", round(sample_variance(diff_independent), 1))
print("  Same seed, ONE shared stream    :", round(sample_variance(diff_shared_stream), 1))
print("  CRN with dedicated streams      :", round(sample_variance(diff_dedicated_streams), 1))
print("A smaller variance of the difference means a sharper comparison of the policies.")

