import heapq

def min_cost_to_connect_cables(cables):
    heapq.heapify(cables)  # будуємо мін-купу
    total_cost = 0

    while len(cables) > 1:
        first = heapq.heappop(cables)   # найменший
        second = heapq.heappop(cables)  # другий найменший

        cost = first + second
        print(f"З'єднуємо {first} + {second} = {cost}")

        total_cost += cost
        heapq.heappush(cables, cost)    # повертаємо результат назад

    print(f"\nМінімальні загальні витрати: {total_cost}")
    return total_cost


cables = [4, 3, 2, 6, 8]
min_cost_to_connect_cables(cables)