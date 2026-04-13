def fifo(pages, capacity):
    memory = []
    queue = []
    faults = 0
    timeline = []
    status_list = []

    for p in pages:
        if p not in memory:
            faults += 1
            status_list.append("Fault")

            if len(memory) < capacity:
                memory.append(p)
                queue.append(p)
            else:
                removed = queue.pop(0)
                memory.remove(removed)
                memory.append(p)
                queue.append(p)
        else:
            status_list.append("Hit")

        timeline.append(memory.copy())

    return faults, timeline, status_list


def lru(pages, capacity):
    memory = []
    faults = 0
    recent = {}
    timeline = []
    status_list = []

    for i, p in enumerate(pages):
        if p not in memory:
            faults += 1
            status_list.append("Fault")

            if len(memory) < capacity:
                memory.append(p)
            else:
                lru_page = min(memory, key=lambda x: recent.get(x, -1))
                memory.remove(lru_page)
                memory.append(p)
        else:
            status_list.append("Hit")

        recent[p] = i
        timeline.append(memory.copy())

    return faults, timeline, status_list


def optimal(pages, capacity):
    memory = []
    faults = 0
    timeline = []
    status_list = []

    for i, p in enumerate(pages):
        if p not in memory:
            faults += 1
            status_list.append("Fault")

            if len(memory) < capacity:
                memory.append(p)
            else:
                future = pages[i + 1:]
                replace = None
                farthest = -1

                for m in memory:
                    if m not in future:
                        replace = m
                        break
                    else:
                        idx = future.index(m)
                        if idx > farthest:
                            farthest = idx
                            replace = m

                memory.remove(replace)
                memory.append(p)
        else:
            status_list.append("Hit")

        timeline.append(memory.copy())

    return faults, timeline, status_list