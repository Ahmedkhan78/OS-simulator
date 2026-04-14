def calculate_metrics(processes, timeline):
    total_time = timeline[-1][2]

    idle = sum(end - start for pid, start, end in timeline if pid == "IDLE")

    cpu_util = ((total_time - idle) / total_time) * 100
    throughput = len(processes) / total_time

    return cpu_util, throughput