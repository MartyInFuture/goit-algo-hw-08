import heapq

def min_cost_connect_cables(lengths):
    if not lengths:
        return 0, []
    if len(lengths) == 1:
        return 0, [] 

    heap = lengths[:]
    heapq.heapify(heap)

    total_cost = 0
    steps = []

    while len(heap) > 1:
        a = heapq.heappop(heap)
        b = heapq.heappop(heap)
        cost = a + b
        total_cost += cost
        steps.append((a, b, cost))
        heapq.heappush(heap, cost)

    return total_cost, steps


if __name__ == "__main__":
    cables = [8, 4, 6, 12]
    total, steps = min_cost_connect_cables(cables)

    print("Мінімальна загальна вартість:", total)
    print("Порядок з'єднань:")
    for a, b, c in steps:
        print(f"{a} + {b} -> {c}")