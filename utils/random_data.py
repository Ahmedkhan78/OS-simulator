import random

def generate_random_processes(n=4, algo="FCFS"):
    processes = []

    for i in range(1, n + 1):
        at = random.randint(0, 5)
        bt = random.randint(1, 10)

        # priority only needed for priority-based algos
        if "Priority" in algo:
            priority = random.randint(1, 10)
        else:
            priority = 0

        processes.append({
            "id": i,
            "at": at,
            "bt": bt,
            "priority": priority
        })

    return processes