# cpu_scheduler.py
# CPU Scheduling Simulator - Interactive Application

def fcfs(processes):
    processes.sort(key=lambda x: x['arrival'])
    current_time = 0
    for p in processes:
        if current_time < p['arrival']:
            current_time = p['arrival']
        p['start'] = current_time
        p['completion'] = current_time + p['burst']
        p['turnaround'] = p['completion'] - p['arrival']
        p['waiting'] = p['turnaround'] - p['burst']
        current_time += p['burst']
    return processes

def sjf(processes):
    processes.sort(key=lambda x: (x['arrival'], x['burst']))
    completed = []
    ready_queue = []
    current_time = 0
    while len(completed) < len(processes):
        for p in processes:
            if p not in completed and p not in ready_queue and p['arrival'] <= current_time:
                ready_queue.append(p)
        if ready_queue:
            ready_queue.sort(key=lambda x: x['burst'])
            p = ready_queue.pop(0)
            p['start'] = current_time
            p['completion'] = current_time + p['burst']
            p['turnaround'] = p['completion'] - p['arrival']
            p['waiting'] = p['turnaround'] - p['burst']
            current_time += p['burst']
            completed.append(p)
        else:
            current_time += 1
    return completed

def priority_scheduling(processes):
    processes.sort(key=lambda x: (x['arrival'], x['priority']))
    completed = []
    ready_queue = []
    current_time = 0
    while len(completed) < len(processes):
        for p in processes:
            if p not in completed and p not in ready_queue and p['arrival'] <= current_time:
                ready_queue.append(p)
        if ready_queue:
            ready_queue.sort(key=lambda x: x['priority'])
            p = ready_queue.pop(0)
            p['start'] = current_time
            p['completion'] = current_time + p['burst']
            p['turnaround'] = p['completion'] - p['arrival']
            p['waiting'] = p['turnaround'] - p['burst']
            current_time += p['burst']
            completed.append(p)
        else:
            current_time += 1
    return completed

def round_robin(processes, quantum):
    processes_copy = [p.copy() for p in processes]
    for p in processes_copy:
        p['remaining'] = p['burst']
        p['start'] = None
        p['completion'] = 0

    queue = []
    current_time = 0
    completed = []
    while len(completed) < len(processes_copy):
        for p in processes_copy:
            if p['arrival'] <= current_time and p not in queue and p['remaining'] > 0:
                queue.append(p)
        if queue:
            p = queue.pop(0)
            if p['start'] is None:
                p['start'] = current_time
            exec_time = min(quantum, p['remaining'])
            p['remaining'] -= exec_time
            current_time += exec_time
            for new_p in processes_copy:
                if new_p['arrival'] <= current_time and new_p not in queue and new_p['remaining'] > 0 and new_p != p:
                    queue.append(new_p)
            if p['remaining'] > 0:
                queue.append(p)
            else:
                p['completion'] = current_time
                p['turnaround'] = p['completion'] - p['arrival']
                p['waiting'] = p['turnaround'] - p['burst']
                completed.append(p)
        else:
            current_time += 1
    return completed

def print_table(processes):
    print("\nPID\tArrival\tBurst\tPriority\tStart\tCompletion\tWaiting\tTurnaround")
    for p in processes:
        print(f"{p['pid']}\t{p['arrival']}\t{p['burst']}\t{p.get('priority', '-')}\t\t{p['start']}\t{p['completion']}\t\t{p['waiting']}\t{p['turnaround']}")
    avg_waiting = sum(p['waiting'] for p in processes)/len(processes)
    avg_turnaround = sum(p['turnaround'] for p in processes)/len(processes)
    print(f"\nAverage Waiting Time: {avg_waiting:.2f}")
    print(f"Average Turnaround Time: {avg_turnaround:.2f}")
    print_gantt(processes)

def print_gantt(processes):
    print("\nGantt Chart:")
    for p in processes:
        print(f"| P{p['pid']} ", end="")
    print("|")
    time_line = [0]
    for p in processes:
        time_line.append(p['completion'])
    for t in time_line:
        print(f"{t}\t", end="")
    print("\n")

def get_sample_data():
    return [
        {'pid': 1, 'arrival': 0, 'burst': 5, 'priority': 2},
        {'pid': 2, 'arrival': 1, 'burst': 3, 'priority': 1},
        {'pid': 3, 'arrival': 2, 'burst': 8, 'priority': 4},
        {'pid': 4, 'arrival': 3, 'burst': 6, 'priority': 3}
    ]

def main():
    print("=== CPU Scheduling Simulator ===")
    print("1. Enter process data manually")
    print("2. Use sample data")
    option = int(input("Select option: "))

    if option == 1:
        n = int(input("Enter number of processes: "))
        processes = []
        for i in range(n):
            pid = i+1
            arrival = int(input(f"Process {pid} Arrival Time: "))
            burst = int(input(f"Process {pid} Burst Time: "))
            priority = int(input(f"Process {pid} Priority (lower=high): "))
            processes.append({'pid': pid, 'arrival': arrival, 'burst': burst, 'priority': priority})
    else:
        processes = get_sample_data()
        print("Using sample data:")
        for p in processes:
            print(p)

    print("\nSelect Scheduling Algorithm:")
    print("1. FCFS")
    print("2. SJF")
    print("3. Priority")
    print("4. Round Robin")
    choice = int(input("Enter choice: "))

    if choice == 1:
        result = fcfs(processes)
    elif choice == 2:
        result = sjf(processes)
    elif choice == 3:
        result = priority_scheduling(processes)
    elif choice == 4:
        quantum = int(input("Enter Time Quantum: "))
        result = round_robin(processes, quantum)
    else:
        print("Invalid choice!")
        return

    print_table(result)

if __name__ == "__main__":
    main()