def fcfs(processes):
    processes.sort(key=lambda x: x['at'])
    time = 0
    timeline = []

    for p in processes:
        if time < p['at']:
            time = p['at']

        start = time
        time += p['bt']
        end = time

        p['ct'] = end
        p['tat'] = p['ct'] - p['at']
        p['wt'] = p['tat'] - p['bt']

        timeline.append((p['id'], start, end))

    return processes, timeline


def sjf(processes):
    processes.sort(key=lambda x: x['at'])

    n = len(processes)
    completed = 0
    time = 0
    visited = [False]*n
    timeline = []

    while completed < n:
        idx = -1
        min_bt = float('inf')

        for i in range(n):
            if processes[i]['at'] <= time and not visited[i]:
                if processes[i]['bt'] < min_bt:
                    min_bt = processes[i]['bt']
                    idx = i

        if idx != -1:
            p = processes[idx]
            start = time
            time += p['bt']
            end = time

            p['ct'] = end
            p['tat'] = p['ct'] - p['at']
            p['wt'] = p['tat'] - p['bt']

            timeline.append((p['id'], start, end))

            visited[idx] = True
            completed += 1
        else:
            time += 1

    return processes, timeline


def priority_scheduling(processes):
    processes.sort(key=lambda x: x['at'])

    n = len(processes)
    completed = 0
    time = 0
    visited = [False]*n
    timeline = []

    while completed < n:
        idx = -1
        highest = float('inf')

        for i in range(n):
            if processes[i]['at'] <= time and not visited[i]:
                if processes[i]['priority'] < highest:
                    highest = processes[i]['priority']
                    idx = i

        if idx != -1:
            p = processes[idx]
            start = time
            time += p['bt']
            end = time

            p['ct'] = end
            p['tat'] = p['ct'] - p['at']
            p['wt'] = p['tat'] - p['bt']

            timeline.append((p['id'], start, end))

            visited[idx] = True
            completed += 1
        else:
            time += 1

    return processes, timeline


def round_robin(processes, quantum):
    processes.sort(key=lambda x: x['at'])

    queue = []
    time = 0
    i = 0

    rem_bt = {p['id']: p['bt'] for p in processes}
    completed = {}
    timeline = []

    while True:
        while i < len(processes) and processes[i]['at'] <= time:
            queue.append(processes[i])
            i += 1

        if not queue:
            if i >= len(processes):
                break
            time += 1
            continue

        p = queue.pop(0)

        start = time
        exec_time = min(quantum, rem_bt[p['id']])
        time += exec_time
        end = time

        timeline.append((p['id'], start, end))

        rem_bt[p['id']] -= exec_time

        while i < len(processes) and processes[i]['at'] <= time:
            queue.append(processes[i])
            i += 1

        if rem_bt[p['id']] > 0:
            queue.append(p)
        else:
            p['ct'] = time
            p['tat'] = p['ct'] - p['at']
            p['wt'] = p['tat'] - p['bt']
            completed[p['id']] = p

        if len(completed) == len(processes):
            break

    return sorted(completed.values(), key=lambda x: x['ct']), timeline