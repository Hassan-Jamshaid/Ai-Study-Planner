import random


def fitness(plan):
    return sum((10 - t["priority"]) * t["hours"] for t in plan if not t["completed"])


def genetic_week_plan(tasks):
    if not tasks:
        return []

    # If only 1 task, just return it
    if len(tasks) == 1:
        return tasks

    population = [random.sample(tasks, len(tasks)) for _ in range(8)]

    for _ in range(10):
        population.sort(key=fitness, reverse=True)
        next_gen = population[:3]

        while len(next_gen) < 8:
            # ensure at least 2 tasks for crossover
            if len(tasks) < 2:
                child = random.sample(tasks, len(tasks))
            else:
                p1, p2 = random.sample(population[:5], 2)
                cut = random.randint(1, len(tasks)-1)
                child = p1[:cut] + p2[cut:]
            next_gen.append(child)

        population = next_gen

    return population[0]
