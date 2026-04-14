def fcfs(requests, head):
    sequence = [head]
    seek = 0

    for r in requests:
        seek += abs(head - r)
        head = r
        sequence.append(head)

    return sequence, seek


def sstf(requests, head):
    requests = requests[:]
    sequence = [head]
    seek = 0

    while requests:
        closest = min(requests, key=lambda x: abs(x - head))
        seek += abs(head - closest)
        head = closest
        sequence.append(head)
        requests.remove(closest)

    return sequence, seek


def scan(requests, head, disk_size=200, direction="right"):
    left = [r for r in requests if r < head]
    right = [r for r in requests if r >= head]

    left.sort(reverse=True)
    right.sort()

    sequence = [head]
    seek = 0

    if direction == "right":
        for r in right:
            seek += abs(head - r)
            head = r
            sequence.append(head)

        seek += abs(head - (disk_size - 1))
        head = disk_size - 1
        sequence.append(head)

        for r in left:
            seek += abs(head - r)
            head = r
            sequence.append(head)

    else:
        for r in left:
            seek += abs(head - r)
            head = r
            sequence.append(head)

        seek += abs(head - 0)
        head = 0
        sequence.append(head)

        for r in right:
            seek += abs(head - r)
            head = r
            sequence.append(head)

    return sequence, seek


def cscan(requests, head, disk_size=200):
    left = [r for r in requests if r < head]
    right = [r for r in requests if r >= head]

    left.sort()
    right.sort()

    sequence = [head]
    seek = 0

    for r in right:
        seek += abs(head - r)
        head = r
        sequence.append(head)

    seek += abs(head - (disk_size - 1))
    head = disk_size - 1
    sequence.append(head)

    seek += abs(head - 0)
    head = 0
    sequence.append(head)

    for r in left:
        seek += abs(head - r)
        head = r
        sequence.append(head)

    return sequence, seek