from collections import deque
import copy


# =========================
# FCFS
# =========================
def fcfs(processes):
    processes = copy.deepcopy(processes)
    processes.sort(key=lambda x: x['at'])

    time = 0
    timeline = []

    for p in processes:
        if time < p['at']:
            timeline.append(("IDLE", time, p['at']))
            time = p['at']

        start = time
        time += p['bt']
        end = time

        p['ct'] = end
        p['tat'] = end - p['at']
        p['wt'] = p['tat'] - p['bt']

        timeline.append((p['id'], start, end))

    return processes, timeline


# =========================
# SJF (Non-preemptive)
# =========================
def sjf(processes):
    processes = copy.deepcopy(processes)
    processes.sort(key=lambda x: x['at'])

    n = len(processes)
    visited = [False] * n
    time = 0
    completed = 0
    timeline = []

    while completed < n:
        idx = -1
        min_bt = float('inf')

        for i in range(n):
            if processes[i]['at'] <= time and not visited[i]:
                if processes[i]['bt'] < min_bt:
                    min_bt = processes[i]['bt']
                    idx = i

        if idx == -1:
            time += 1
            continue

        p = processes[idx]
        start = time
        time += p['bt']
        end = time

        p['ct'] = end
        p['tat'] = end - p['at']
        p['wt'] = p['tat'] - p['bt']

        timeline.append((p['id'], start, end))
        visited[idx] = True
        completed += 1

    return processes, timeline


# =========================
# PRIORITY (Non-preemptive)
# =========================
def priority_scheduling(processes):
    processes = copy.deepcopy(processes)
    processes.sort(key=lambda x: x['at'])

    n = len(processes)
    visited = [False] * n
    time = 0
    completed = 0
    timeline = []

    while completed < n:
        idx = -1
        best = float('inf')

        for i in range(n):
            if processes[i]['at'] <= time and not visited[i]:
                if processes[i]['priority'] < best:
                    best = processes[i]['priority']
                    idx = i

        if idx == -1:
            time += 1
            continue

        p = processes[idx]
        start = time
        time += p['bt']
        end = time

        p['ct'] = end
        p['tat'] = end - p['at']
        p['wt'] = p['tat'] - p['bt']

        timeline.append((p['id'], start, end))
        visited[idx] = True
        completed += 1

    return processes, timeline


# =========================
# SRTF (FIXED IDLE BUG)
# =========================
def srtf(processes):
    processes = copy.deepcopy(processes)
    processes.sort(key=lambda x: x['at'])

    time = 0
    completed = 0
    n = len(processes)

    for p in processes:
        p['rt'] = p['bt']

    timeline = []

    while completed < n:
        ready = [p for p in processes if p['at'] <= time and p['rt'] > 0]

        if not ready:
            time += 1
            continue

        current = min(ready, key=lambda x: x['rt'])

        start = time
        time += 1
        current['rt'] -= 1
        end = time

        timeline.append((current['id'], start, end))

        if current['rt'] == 0:
            current['ct'] = time
            current['tat'] = time - current['at']
            current['wt'] = current['tat'] - current['bt']
            completed += 1

    return processes, timeline


# =========================
# PRIORITY PREEMPTIVE
# =========================
def priority_preemptive(processes):
    processes = copy.deepcopy(processes)
    processes.sort(key=lambda x: x['at'])

    time = 0
    completed = 0
    n = len(processes)

    for p in processes:
        p['rt'] = p['bt']

    timeline = []

    while completed < n:
        ready = [p for p in processes if p['at'] <= time and p['rt'] > 0]

        if not ready:
            time += 1
            continue

        current = min(ready, key=lambda x: x['priority'])

        start = time
        time += 1
        current['rt'] -= 1
        end = time

        timeline.append((current['id'], start, end))

        if current['rt'] == 0:
            current['ct'] = time
            current['tat'] = time - current['at']
            current['wt'] = current['tat'] - current['bt']
            completed += 1

    return processes, timeline


# =========================
# ROUND ROBIN (SAFE COPY)
# =========================
def round_robin(processes, quantum):
    processes = copy.deepcopy(processes)
    processes.sort(key=lambda x: x['at'])

    queue = []
    time = 0
    i = 0

    rem = {p['id']: p['bt'] for p in processes}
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
        exec_time = min(quantum, rem[p['id']])
        time += exec_time
        end = time

        timeline.append((p['id'], start, end))

        rem[p['id']] -= exec_time

        while i < len(processes) and processes[i]['at'] <= time:
            queue.append(processes[i])
            i += 1

        if rem[p['id']] > 0:
            queue.append(p)
        else:
            p['ct'] = time
            p['tat'] = time - p['at']
            p['wt'] = p['tat'] - p['bt']
            completed[p['id']] = p

        if len(completed) == len(processes):
            break

    return sorted(completed.values(), key=lambda x: x['ct']), timeline


# =========================
# MLQ (FIXED STRUCTURE)
# =========================
def mlq(processes):
    processes = copy.deepcopy(processes)

    q1, q2, q3 = [], [], []

    for p in processes:
        if p['priority'] <= 2:
            q1.append(p)
        elif p['priority'] <= 5:
            q2.append(p)
        else:
            q3.append(p)

    time = 0
    timeline = []

    def run_fcfs(q):
        nonlocal time
        res = []

        for p in q:
            start = time
            time += p['bt']
            end = time

            timeline.append((p['id'], start, end))

            p['ct'] = time
            p['tat'] = time - p['at']
            p['wt'] = p['tat'] - p['bt']
            res.append(p)

        return res

    def run_sjf(q):
        nonlocal time
        q.sort(key=lambda x: x['bt'])
        return run_fcfs(q)

    def run_rr(q):
        nonlocal time
        rem = {p['id']: p['bt'] for p in q}
        res = []
        queue = q[:]

        while queue:
            p = queue.pop(0)

            start = time
            exec_time = min(2, rem[p['id']])
            time += exec_time
            rem[p['id']] -= exec_time
            end = time

            timeline.append((p['id'], start, end))

            if rem[p['id']] > 0:
                queue.append(p)
            else:
                p['ct'] = time
                p['tat'] = time - p['at']
                p['wt'] = p['tat'] - p['bt']
                res.append(p)

        return res

    return run_rr(q1) + run_sjf(q2) + run_fcfs(q3), timeline


# =========================
# MLFQ (FIXED IMPORT + SAFE)
# =========================
def mlfq(processes):
    processes = copy.deepcopy(processes)

    q1 = deque()
    q2 = deque()
    q3 = deque()

    time = 0
    timeline = []

    rem = {p['id']: p['bt'] for p in processes}
    arrived = sorted(processes, key=lambda x: x['at'])
    i = 0

    def add():
        nonlocal i
        while i < len(arrived) and arrived[i]['at'] <= time:
            q1.append(arrived[i])
            i += 1

    def execute(p, q):
        nonlocal time
        start = time
        exec_time = min(q, rem[p['id']])
        time += exec_time
        rem[p['id']] -= exec_time
        end = time

        timeline.append((p['id'], start, end))

        if rem[p['id']] == 0:
            p['ct'] = time
            p['tat'] = time - p['at']
            p['wt'] = p['tat'] - p['bt']
            return True
        return False

    while True:
        add()

        if q1:
            p = q1.popleft()
            if not execute(p, 2):
                q2.append(p)
            continue

        if q2:
            p = q2.popleft()
            if not execute(p, 4):
                q3.append(p)
            continue

        if q3:
            p = q3.popleft()
            start = time
            time += rem[p['id']]
            end = time

            timeline.append((p['id'], start, end))

            rem[p['id']] = 0
            p['ct'] = time
            p['tat'] = time - p['at']
            p['wt'] = p['tat'] - p['bt']
            continue

        if i >= len(arrived):
            break

        time += 1

    return processes, timeline