# Assignment 1, Question 1
# Single-server FIFO queue: hand simulation table, averages and utilisation.
#
# Name: Aakash Chandra | Roll no: 102317242
#
# Only plain Python is used, so nothing needs to be installed.
# Run it with:  python q1_queue.py

# ---------------------------------------------------------------
# 1) The data given in the question (all times are in minutes)
# ---------------------------------------------------------------
# Customer 1 arrives at t = 0, so we store 0 as its inter-arrival time.
inter_arrival = [0, 3, 2, 5, 1, 4, 6, 2]
service_time = [4, 5, 3, 2, 6, 3, 4, 3]

number_of_customers = len(service_time)

# Empty lists where we will store the answers for every customer
arrival_list = []
start_list = []
end_list = []
wait_list = []
system_list = []
idle_list = []

# ---------------------------------------------------------------
# 2) The simulation loop (one customer at a time, FIFO)
# ---------------------------------------------------------------
clock = 0              # arrival clock
server_free_at = 0     # the time at which the teller becomes free

for i in range(number_of_customers):
    # Arrival time = previous arrival time + inter-arrival time
    clock = clock + inter_arrival[i]
    arrival = clock

    # Service can only start when the customer has arrived AND the server is free
    if arrival >= server_free_at:
        start = arrival
        idle = arrival - server_free_at   # the server sat idle for this long
    else:
        start = server_free_at
        idle = 0

    end = start + service_time[i]
    wait = start - arrival
    time_in_system = end - arrival

    # Save everything
    arrival_list.append(arrival)
    start_list.append(start)
    end_list.append(end)
    wait_list.append(wait)
    system_list.append(time_in_system)
    idle_list.append(idle)

    # The server becomes free when this customer leaves
    server_free_at = end

# ---------------------------------------------------------------
# 3) Print the table
# ---------------------------------------------------------------
print("Cust | Arrival | Start | End | Wait | In system | Idle")
print("-----+---------+-------+-----+------+-----------+-----")
for i in range(number_of_customers):
    print(f"{i + 1:4d} | {arrival_list[i]:7d} | {start_list[i]:5d} | {end_list[i]:3d} | "
          f"{wait_list[i]:4d} | {system_list[i]:9d} | {idle_list[i]:4d}")

# ---------------------------------------------------------------
# 4) Performance measures (part b)
# ---------------------------------------------------------------
average_wait = sum(wait_list) / number_of_customers

# How many customers had to wait (wait greater than 0)?
count_waited = 0
for w in wait_list:
    if w > 0:
        count_waited = count_waited + 1
probability_wait = count_waited / number_of_customers

average_system_time = sum(system_list) / number_of_customers

total_time = end_list[-1]            # the run ends when the last customer leaves
busy_time = sum(service_time)        # total time the server was working
utilisation = busy_time / total_time

print()
print("Average waiting time in queue :", average_wait, "min")
print("P(an arriving customer waits) :", count_waited, "/", number_of_customers, "=", probability_wait)
print("Average time in system        :", average_system_time, "min")
print("Total idle time               :", sum(idle_list), "min")
print("Server busy time              :", busy_time, "min out of", total_time, "min")
print("Utilisation (rho)             :", utilisation)

# A second way to see utilisation: arrival rate versus service rate
mean_iat = sum(inter_arrival[1:]) / (number_of_customers - 1)   # skip customer 1
mean_service = sum(service_time) / number_of_customers
print("Mean inter-arrival time       :", round(mean_iat, 4), "min")
print("Mean service time             :", mean_service, "min")
print("Offered load (service/IAT)    :", round(mean_service / mean_iat, 4), "(more than 1, so the queue keeps growing)")

# ---------------------------------------------------------------
# 5) Part (c): why queue length must be time-weighted
# ---------------------------------------------------------------
# Walk through the clock minute by minute. In every minute we count
# how many customers are standing in the queue (arrived but not yet started).
area_under_queue = 0
for minute in range(total_time):
    people_in_queue = 0
    for i in range(number_of_customers):
        if arrival_list[i] <= minute and minute < start_list[i]:
            people_in_queue = people_in_queue + 1
    area_under_queue = area_under_queue + people_in_queue * 1   # each step lasts 1 minute

time_weighted_average = area_under_queue / total_time
print()
print("Area under queue-length curve :", area_under_queue, "customer-minutes")
print("Time-weighted mean queue length:", time_weighted_average)

# Now the WRONG way: look at the queue length only at event instants
# (every arrival and every departure) and take a simple average.
event_times = arrival_list + end_list
event_times.sort()
total_seen = 0
for t in event_times:
    people_in_queue = 0
    for i in range(number_of_customers):
        # use a tiny shift so we look just after the event happened
        if arrival_list[i] <= t and t < start_list[i]:
            people_in_queue = people_in_queue + 1
    total_seen = total_seen + people_in_queue
simple_event_average = total_seen / len(event_times)
print("Simple event average (wrong)   :", round(simple_event_average, 4))
print("The two numbers differ, which is why we weight by how long each queue length lasts.")

