import heapq

# ==========================================
# Question 0.4: Breadth-First Search (BFS)
# ==========================================
def bfs(graph, start, goal):
    print("--- BFS Trace ---")
    queue = [(start, [start])]
    visited_set = {start}
    expansion_order = []

    while queue:
        node, path = queue.pop(0)
        expansion_order.append(node)
        print(f"Expanding: {node}, Current Path: {path}")

        if node == goal:
            print(f"Goal found!\nExpansion order: {expansion_order}")
            print(f"Returned path: {path}\n")
            return

        # Visit neighbors in alphabetical order
        for neighbor in sorted(graph.get(node, [])):
            if neighbor not in visited_set:
                visited_set.add(neighbor)
                queue.append((neighbor, path + [neighbor]))

# Graph from Q 0.4 (Unweighted)
graph_bfs = {
    'Start': ['A'],
    'A': ['B', 'C', 'Start'],
    'B': ['A', 'D'],
    'C': ['A', 'D'],
    'D': ['B', 'C', 'Goal'],
    'Goal': ['D']
}

bfs(graph_bfs, 'Start', 'Goal')


# ==========================================
# Question 0bis.3: Uniform-Cost Search (UCS)
# ==========================================
def ucs(graph, start, goal):
    print("--- UCS Trace ---")
    # Priority Queue stores tuples: (cost, node, path)
    queue = [(0, start, [start])]
    visited = set()
    expansion_order = []

    while queue:
        cost, node, path = heapq.heappop(queue)

        if node in visited:
            continue

        visited.add(node)
        expansion_order.append(node)
        print(f"Expanding: {node}, Cost: {cost}, Path: {path}")

        if node == goal:
            print(f"Goal found!\nExpansion order: {expansion_order}")
            print(f"Optimal path: {path}, Total cost: {cost}\n")
            return

        for neighbor, edge_cost in sorted(graph.get(node, {}).items()):
            if neighbor not in visited:
                total_cost = cost + edge_cost
                # heapq naturally breaks ties by comparing the 'neighbor' string alphabetically
                heapq.heappush(queue, (total_cost, neighbor, path + [neighbor]))

# Graph from Q 0bis.3 (Weighted)
graph_ucs = {
    'Start': {'A': 2, 'B': 1, 'C': 4},
    'A': {'Start': 2, 'B': 5, 'C': 2, 'Goal': 7},
    'B': {'Start': 1, 'A': 5, 'Goal': 12},
    'C': {'Start': 4, 'A': 2, 'Goal': 6},
    'Goal': {'A': 7, 'B': 12, 'C': 6}
}

ucs(graph_ucs, 'Start', 'Goal')


# ==========================================
# Question 3 Part B: A* Search Algorithm
# ==========================================
def astar(graph, heuristics, start, goal):
    print("--- A* Trace ---")
    # Priority Queue stores tuples: (f_score, node, path, g_score)
    queue = [(heuristics[start], start, [start], 0)]
    visited = set()
    expansion_order = []

    while queue:
        f_score, node, path, g_score = heapq.heappop(queue)

        if node in visited:
            continue

        visited.add(node)
        expansion_order.append(node)
        print(f"Expanding: {node}, g: {g_score}, h: {heuristics.get(node, 0)}, f: {f_score}, Path: {path}")

        if node == goal:
            print(f"Goal found!\nExpansion order: {expansion_order}")
            print(f"Optimal path: {path}, Total cost (g): {g_score}\n")
            return

        for neighbor, edge_cost in sorted(graph.get(node, {}).items()):
            if neighbor not in visited:
                new_g = g_score + edge_cost
                new_f = new_g + heuristics.get(neighbor, 0)
                heapq.heappush(queue, (new_f, neighbor, path + [neighbor], new_g))

# Graph and Heuristics from Q 3 & 4
graph_astar = {
    'Start': {'A': 2, 'B': 3, 'D': 5},
    'A': {'Start': 2, 'C': 4},
    'B': {'Start': 3, 'D': 4},
    'C': {'A': 4, 'D': 1, 'Goal': 2},
    'D': {'Start': 5, 'B': 4, 'C': 1, 'Goal': 5},
    'Goal': {'C': 2, 'D': 5}
}

heuristics_astar = {
    'Start': 3,
    'A': 2,
    'B': 5,
    'C': 2,
    'D': 1,
    'Goal': 0
}

astar(graph_astar, heuristics_astar, 'Start', 'Goal')


# ==========================================
# Question 5 : The weighted A* algorithm
# ==========================================
def weighted_astar(graph, heuristics, start, goal, w):
    # Priority Queue stores tuples: (f_score, node, path, g_score)
    queue = [(w*heuristics[start], start, [start], 0)]
    visited = set()
    expanded_count = 0

    print(f"--- Weighted A* Trace (w={w}) ---")
    while queue:
        fw_score, node, path, g_score = heapq.heappop(queue)

        if node in visited:
            continue
        
        visited.add(node)
        expanded_count+=1

        if node == goal:
            return path, g_score, expanded_count

        for neighbor, edge_cost in sorted(graph.get(node, {}).items()):
            if neighbor not in visited:
                new_g = g_score + edge_cost

                new_f = new_g + (w*heuristics.get(neighbor, 0))
                heapq.heappush(queue, (new_f, neighbor, path + [neighbor], new_g))
    
    return None, 0, expanded_count

h1 = {'Start': 3, 'A': 2, 'B': 5, 'C': 2, 'D': 1, 'Goal': 0}

# 5.2 Experiments for w in {1, 1.5, 2, 3}
weights = [1, 1.5, 2, 3]
results = {}

for w in weights:
    path, cost, expanded = weighted_astar(graph_astar, h1, 'Start', 'Goal', w)
    results[w] = {"path": path, "cost": cost, "expanded": expanded}

# Display Results
print("\n--- Summary of Results ---")
print(f"{'w':<5} | {'Path':<25} | {'Cost':<5} | {'Nodes Expanded':<15}")
print("-" * 60)
for w in weights:
    res = results[w]
    print(f"{w:<5} | {str(res['path']):<25} | {res['cost']:<5} | {res['expanded']:<15}")