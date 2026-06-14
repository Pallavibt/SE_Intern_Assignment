import heapq

def can_attend_all(events):
    events = sorted(events, key=lambda x: x[0])

    for i in range(1, len(events)):
        if events[i][0] < events[i - 1][1]:
            return False

    return True

def min_rooms_required(events):
    if not events:
        return 0

    events = sorted(events, key=lambda x: x[0])

    room_heap = [events[0][1]]

    for start, end in events[1:]:
        if start >= room_heap[0]:
            heapq.heappop(room_heap)

        heapq.heappush(room_heap, end)

    return len(room_heap)