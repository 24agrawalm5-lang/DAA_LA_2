import itertools
import random
import time

def random_scheduling(events):
    random.shuffle(events)
    selected = []
    last_end = 0
    for name, start, end in events:
        if start >= last_end:
            selected.append((name, start, end))
            last_end = end
    return selected

def brute_force_selection(events):
    max_set = []
    for r in range(1, len(events) + 1):
        for combo in itertools.combinations(events, r):
            combo = sorted(combo, key=lambda x: x[1])
            if all(combo[i][2] <= combo[i + 1][1] for i in range(len(combo) - 1)):
                if len(combo) > len(max_set):
                    max_set = combo
    return list(max_set)

def compare_methods(events):
    start = time.time()
    random_result = random_scheduling(events.copy())
    end = time.time()
    print(f"Random Method: {len(random_result)} events | Time: {end - start:.6f} sec")

    start = time.time()
    brute_result = brute_force_selection(events.copy())
    end = time.time()
    print(f"Brute Force Method: {len(brute_result)} events | Time: {end - start:.6f} sec")

events = [("A", 1, 2), ("B", 2, 4), ("C", 3, 5), ("D", 0, 6)]
compare_methods(events)
