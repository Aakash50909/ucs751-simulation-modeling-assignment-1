# Assignment 1, Question 4
# (a) Petri net for mutual exclusion: incidence matrix, reachability, place invariant
# (c) Wolfram Rule 90 cellular automaton with double buffering
#
# Name: Aakash Chandra | Roll no: 102317242
#
# Run it with:  python q4_petri_ca.py

# ===============================================================
# PART (a): Petri net with two processes and one mutex
# ===============================================================
# Places (the order matters, we use the index to read the marking):
#   0 idle_A   1 crit_A   2 idle_B   3 crit_B   4 mutex
place_names = ["idle_A", "crit_A", "idle_B", "crit_B", "mutex"]

# Transitions:
#   0 enter_A   1 exit_A   2 enter_B   3 exit_B
transition_names = ["enter_A", "exit_A", "enter_B", "exit_B"]

# "pre[p][t]" = tokens that transition t TAKES from place p
# "post[p][t]" = tokens that transition t PUTS into place p
#              enter_A exit_A enter_B exit_B
pre = [
    [1, 0, 0, 0],   # idle_A
    [0, 1, 0, 0],   # crit_A
    [0, 0, 1, 0],   # idle_B
    [0, 0, 0, 1],   # crit_B
    [1, 0, 1, 0],   # mutex  (taken when somebody enters)
]
post = [
    [0, 1, 0, 0],   # idle_A
    [1, 0, 0, 0],   # crit_A
    [0, 0, 0, 1],   # idle_B
    [0, 0, 1, 0],   # crit_B
    [0, 1, 0, 1],   # mutex  (given back when somebody exits)
]

# Initial marking M0: both processes idle, mutex is free
M0 = [1, 0, 1, 0, 1]

# Incidence matrix A = post - pre
print("Incidence matrix A (rows = places, columns = transitions)")
print("          ", transition_names)
incidence = []
for p in range(5):
    row = []
    for t in range(4):
        row.append(post[p][t] - pre[p][t])
    incidence.append(row)
    print(f"{place_names[p]:8s}", row)


def is_enabled(marking, t):
    # A transition can fire if every input place has enough tokens
    for p in range(5):
        if marking[p] < pre[p][t]:
            return False
    return True


def fire(marking, t):
    # Returns the new marking after firing transition t
    new_marking = []
    for p in range(5):
        new_marking.append(marking[p] - pre[p][t] + post[p][t])
    return new_marking


# Find ALL reachable markings by exploring step by step (breadth-first search)
reachable = [M0]
to_explore = [M0]
while len(to_explore) > 0:
    current = to_explore.pop(0)
    for t in range(4):
        if is_enabled(current, t):
            nxt = fire(current, t)
            if nxt not in reachable:
                reachable.append(nxt)
                to_explore.append(nxt)

print()
print("Reachable markings [idle_A, crit_A, idle_B, crit_B, mutex]:")
for marking in reachable:
    print("  ", marking)

# Place invariant y = (0, 1, 0, 1, 1):  M(crit_A) + M(crit_B) + M(mutex) = 1
y = [0, 1, 0, 1, 1]

# Check y^T * A = 0 (this is what makes y an invariant)
print()
print("Check y^T A for each transition (all must be 0):")
for t in range(4):
    total = 0
    for p in range(5):
        total = total + y[p] * incidence[p][t]
    print("  ", transition_names[t], "->", total)

# Check the invariant in every reachable marking, and look for the bad state
both_in_critical = False
for marking in reachable:
    value = marking[1] + marking[3] + marking[4]
    if value != 1:
        print("Invariant broken at", marking)
    if marking[1] == 1 and marking[3] == 1:
        both_in_critical = True
print("Is any reachable marking with both A and B in the critical section?", both_in_critical)

# ===============================================================
# PART (c): Rule 90 cellular automaton, 9 cells, periodic boundary
# ===============================================================
print()
print("PART (c) Rule 90")


def rule90_step(old):
    # DOUBLE BUFFERING: we read from 'old' and write into a separate 'new' list.
    n = len(old)
    new = [0] * n
    for i in range(n):
        left = old[(i - 1) % n]     # % n makes the edges wrap around (periodic)
        right = old[(i + 1) % n]
        new[i] = left ^ right       # ^ is XOR
    return new


def rule90_step_in_place_wrong(cells):
    # THE WRONG WAY: we overwrite the same list while still reading from it.
    # By the time we reach cell i, cell i-1 already holds its NEW value.
    n = len(cells)
    for i in range(n):
        left = cells[(i - 1) % n]
        right = cells[(i + 1) % n]
        cells[i] = left ^ right
    return cells


grid = [0, 0, 0, 0, 1, 0, 0, 0, 0]
print("t = 0 :", grid)
for t in range(1, 4):
    grid = rule90_step(grid)
    print("t =", t, ":", grid)

print()
print("What happens if we update in place (single array)?")
wrong = [0, 0, 0, 0, 1, 0, 0, 0, 0]
for t in range(1, 4):
    wrong = rule90_step_in_place_wrong(wrong)
    print("t =", t, ":", wrong, "  <- different, so the result is wrong")

# Bonus: the famous Sierpinski triangle pattern on a wider grid
print()
print("Bonus: Rule 90 on 31 cells for 16 steps (# means 1)")
width = 31
cells = [0] * width
cells[width // 2] = 1
for step in range(16):
    line = ""
    for value in cells:
        if value == 1:
            line = line + "#"
        else:
            line = line + "."
    print(line)
    cells = rule90_step(cells)

