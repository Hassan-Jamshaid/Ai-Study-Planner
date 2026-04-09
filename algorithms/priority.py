import heapq
from datetime import datetime


def priority_schedule(tasks):
    heap = []

    for idx, t in enumerate(tasks):
        deadline = datetime.strptime(t["deadline"], "%Y-%m-%d")
        urgency = (deadline - datetime.now()).days
        heapq.heappush(heap, (urgency + t["priority"], idx, t))

    return [heapq.heappop(heap)[2] for _ in range(len(heap))]
