def greedy_daily_plan(tasks, max_hours):
    plan = []
    used_hours = 0

    for t in tasks:
        if t["completed"]:
            continue
        if used_hours + t["hours"] <= max_hours:
            plan.append(t)
            used_hours += t["hours"]

    return plan
