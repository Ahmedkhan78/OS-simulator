def fcfs(processes):
    n = len(processes)
    wt = [0] * n
    tat = [0] * n

    for i in range(1, n):
        wt[i] = wt[i-1] + processes[i-1][1]

    for i in range(n):
        tat[i] = wt[i] + processes[i][1]

    return wt, tat