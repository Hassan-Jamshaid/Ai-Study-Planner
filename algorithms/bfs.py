from collections import deque

SUBJECT_GRAPH = {
    "Programming": {
        "Basics": ["Variables", "Data Types"],
        "Variables": ["Conditions"],
        "Conditions": ["Loops"],
        "Loops": ["Functions"],
        "Functions": ["OOP"],
        "OOP": []
    },
    "Math": {
        "Basics": ["Algebra"],
        "Algebra": ["Calculus"],
        "Calculus": ["Differential Equations"],
        "Differential Equations": []
    },
    "AI": {
        "Basics": ["Search Algorithms"],
        "Search Algorithms": ["Heuristics"],
        "Heuristics": ["Machine Learning"],
        "Machine Learning": []
    }
}


def bfs_topic_order(subject):
    if subject not in SUBJECT_GRAPH:
        return ["Introduction", "Core Concepts", "Advanced Topics"]

    graph = SUBJECT_GRAPH[subject]
    visited = []
    queue = deque(["Basics"])

    while queue:
        node = queue.popleft()
        if node not in visited:
            visited.append(node)
            queue.extend(graph.get(node, []))

    return visited
