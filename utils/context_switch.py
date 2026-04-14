def apply_context_switch(timeline, cs_time):
    if cs_time <= 0 or not timeline:
        return timeline

    new_timeline = []
    current_time = 0

    for i in range(len(timeline)):
        pid, start, end = timeline[i]
        duration = end - start

        # place block
        new_start = current_time
        new_end = current_time + duration

        new_timeline.append((pid, new_start, new_end))
        current_time = new_end

        # add CS only between processes (NOT IDLE)
        if i < len(timeline) - 1:
            next_pid = timeline[i + 1][0]

            if pid not in ("IDLE", "CS") and next_pid not in ("IDLE", "CS"):
                if pid != next_pid:
                    cs_start = current_time
                    cs_end = current_time + cs_time

                    new_timeline.append(("CS", cs_start, cs_end))
                    current_time = cs_end

    return new_timeline


def recompute_metrics(processes, timeline):
    completion_time = {}

    for pid, start, end in timeline:
        if pid not in ("IDLE", "CS"):
            completion_time[pid] = end

    for p in processes:
        p['ct'] = completion_time[p['id']]
        p['tat'] = p['ct'] - p['at']
        p['wt'] = p['tat'] - p['bt']

    return processes


def cpu_utilization(processes, timeline):
    if not timeline:
        return 0, 0

    total_time = timeline[-1][2]

    idle_cs_time = sum(
        (end - start)
        for pid, start, end in timeline
        if pid in ("IDLE", "CS")
    )

    busy_time = total_time - idle_cs_time

    cpu_util = (busy_time / total_time) * 100
    throughput = len(processes) / total_time

    return cpu_util, throughput