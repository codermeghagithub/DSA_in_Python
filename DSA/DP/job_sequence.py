# by greedy method

def job_sequencing_dsu(jobs):  #* here we are using 2d list 

    n = len(jobs)

    # Step 1: Sort jobs by decreasing profit using Bubble Sort
    for i in range(n - 1):
        for j in range(n - 1 - i):

            if jobs[j][2] < jobs[j + 1][2]:

                temp = jobs[j]
                jobs[j] = jobs[j + 1]
                jobs[j + 1] = temp

    # Step 2: Find maximum deadline manually
    max_deadline = jobs[0][1]

    for i in range(1, n):

        if jobs[i][1] > max_deadline:
            max_deadline = jobs[i][1]

    if max_deadline > n:
        max_deadline = n

    # Step 3: Initialize parent array
    parent = []

    for i in range(max_deadline + 1):
        parent.append(i)

    # Step 4: Initialize slots
    slots = [None] * (max_deadline + 1)

    total_profit = 0

    # Step 5: Find operation with path compression
    def find(x):

        if parent[x] != x:
            parent[x] = find(parent[x])

        return parent[x]

    # Step 6: Process each job
    for job in jobs:

        job_id = job[0]
        deadline = job[1]
        profit = job[2]

        # Find latest available slot
        available_slot = find(min(deadline, max_deadline))

        if available_slot > 0:

            slots[available_slot] = job_id

            total_profit += profit

            # Mark slot as occupied
            parent[available_slot] = find(available_slot - 1)

    # Step 7: Display result
    print("Scheduled Jobs:", slots[1:])
    print("Maximum Profit:", total_profit)


# Main program
jobs = [
    ("J1", 2, 100),
    ("J2", 1, 50),
    ("J3", 2, 10),
    ("J4", 1, 20),
    ("J5", 3, 30)
]

job_sequencing_dsu(jobs)



# 1. Start

# 2. Sort all jobs in decreasing order of profit
#    using Bubble Sort.

# 3. Find the maximum deadline:
#       max_deadline = maximum deadline among jobs

# 4. If max_deadline > n:
#       max_deadline = n

# 5. Initialize parent array:
#       For i = 0 to max_deadline:
#           parent[i] = i

# 6. Initialize slots array:
#       slots[0...max_deadline] = None

# 7. Set total_profit = 0

# 8. Define FIND(x):
#       If parent[x] != x:
#           parent[x] = FIND(parent[x])
#       Return parent[x]

# 9. For each job in sorted order:

#       job_id = job[0]
#       deadline = job[1]
#       profit = job[2]

#       available_slot = FIND(min(deadline, max_deadline))

#       If available_slot > 0:

#           slots[available_slot] = job_id

#           total_profit = total_profit + profit

#           parent[available_slot] =
#               FIND(available_slot - 1)

# 10. Display:
#        Scheduled Jobs = slots[1...max_deadline]
#        Maximum Profit = total_profit

# 11. Stop

