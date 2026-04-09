from datetime import datetime
from algorithms.bfs import bfs_topic_order


def planner_agent(tasks):
    for t in tasks:
        # BFS topic sequencing
        t["topics"] = bfs_topic_order(t["subject"])

        if not t["completed"]:
            t["priority"] += 1


def monitor_agent(tasks):
    for t in tasks:
        if not t["completed"]:
            deadline = datetime.strptime(t["deadline"], "%Y-%m-%d")
            if deadline < datetime.now():
                t["priority"] += 3


def feedback_agent(tasks):
    for t in tasks:
        if t["completed"]:
            t["priority"] = max(1, t["priority"] - 2)
