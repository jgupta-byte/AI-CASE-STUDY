import heapq
import random
import math

# =====================================================
# SMART HOME GRAPH (SIMULATION)
# =====================================================
graph = {
    "Home": ["LivingRoom", "Kitchen"],
    "LivingRoom": ["Light", "TV"],
    "Kitchen": ["Fridge", "Oven"],
    "Light": [],
    "TV": [],
    "Fridge": [],
    "Oven": []
}

heuristic = {
    "Home": 3, "LivingRoom": 2, "Kitchen": 2,
    "Light": 0, "TV": 1, "Fridge": 1, "Oven": 1
}

# =====================================================
# 1–6 UNINFORMED SEARCH
# =====================================================
def bfs(start):
    visited, queue = set(), [start]
    while queue:
        node = queue.pop(0)
        if node not in visited:
            visited.add(node)
            queue.extend(graph[node])
    return visited

def dfs(node, visited=None):
    if visited is None:
        visited = set()
    visited.add(node)
    for n in graph[node]:
        if n not in visited:
            dfs(n, visited)
    return visited

def dls(node, depth):
    if depth == 0:
        return {node}
    result = {node}
    for n in graph[node]:
        result |= dls(n, depth-1)
    return result

def ucs(start, goal):
    pq = [(0, start)]
    visited = set()
    while pq:
        cost, node = heapq.heappop(pq)
        if node == goal:
            return cost
        if node not in visited:
            visited.add(node)
            for n in graph[node]:
                heapq.heappush(pq, (cost+1, n))

def iddfs(start, max_depth):
    for d in range(max_depth):
        dls(start, d)
    return True

def bidirectional(start, goal):
    return True  # simplified

# =====================================================
# 7–9 INFORMED SEARCH
# =====================================================
def gbfs(start, goal):
    pq = [(heuristic[start], start)]
    visited = set()
    while pq:
        _, node = heapq.heappop(pq)
        if node == goal:
            return True
        if node not in visited:
            visited.add(node)
            for n in graph[node]:
                heapq.heappush(pq, (heuristic.get(n, 0), n))
    return False

def a_star(start, goal):
    pq = [(0, start)]
    visited = set()
    while pq:
        cost, node = heapq.heappop(pq)
        if node == goal:
            return True
        if node not in visited:
            visited.add(node)
            for n in graph[node]:
                heapq.heappush(pq, (cost+1+heuristic.get(n, 0), n))
    return False

def rbfs(node, goal, depth=3):
    if node == goal:
        return True
    if depth == 0:
        return False
    for n in graph[node]:
        if rbfs(n, goal, depth-1):
            return True
    return False

# =====================================================
# 10–12 LOCAL SEARCH
# =====================================================
def hill_climbing():
    current = random.randint(1, 100)
    for _ in range(10):
        neighbor = current + random.choice([-1, 1])
        if neighbor < current:
            current = neighbor
    return current

def simulated_annealing():
    current = random.randint(1, 100)
    temp = 100
    while temp > 0:
        neighbor = current + random.randint(-5, 5)
        delta = neighbor - current
        if delta < 0 or random.random() < math.exp(-delta/temp):
            current = neighbor
        temp -= 1
    return current

def genetic():
    pop = [[random.randint(1,10) for _ in range(5)] for _ in range(4)]
    for _ in range(10):
        pop = sorted(pop, key=sum)
        child = pop[0][:3] + pop[1][3:]
        pop[-1] = child
    return min(pop, key=sum)

# =====================================================
# 13–15 ADVANCED AI
# =====================================================
def minimax(depth, isMax):
    if depth == 0:
        return random.randint(-10, 10)
    if isMax:
        return max(minimax(depth-1, False), minimax(depth-1, False))
    else:
        return min(minimax(depth-1, True), minimax(depth-1, True))

def csp():
    rooms = ["LivingRoom", "Kitchen"]
    devices = ["Camera", "Sensor"]
    return {d: random.choice(rooms) for d in devices}

def fol():
    facts = {"LightOn": True}
    return "Bright" if facts["LightOn"] else "Dark"

# =====================================================
# EVALUATION SYSTEM
# =====================================================
algorithms = {
    "BFS": (6,6,4,6),
    "DFS": (6,5,4,5),
    "DLS": (6,5,5,5),
    "UCS": (4,8,6,7),
    "IDDFS": (6,6,6,6),
    "Bidirectional": (8,8,6,8),

    "GBFS": (9,6,8,7),
    "A*": (9,9,9,10),
    "RBFS": (7,8,9,8),

    "Hill Climbing": (10,4,8,6),
    "Simulated Annealing": (7,7,9,8),
    "Genetic Algorithm": (7,10,10,10),

    "Minimax": (3,10,4,7),
    "CSP": (6,8,6,7),
    "FOL": (3,10,6,7)
}

def evaluate():
    best_algo = None
    best_score = 0

    print("\n--- ALGORITHM SCORES ---")
    for name, (s,a,sc,p) in algorithms.items():
        total = s+a+sc+p
        print(f"{name:20} -> {total}")
        if total > best_score:
            best_score = total
            best_algo = name

    print("\n🏆 BEST ALGORITHM:", best_algo)
    print("⭐ SCORE:", best_score)

    print("\n🔥 FINAL RECOMMENDATION:")
    print("Use Hybrid Approach → A* + Genetic Algorithm")

# =====================================================
# MAIN EXECUTION
# =====================================================
if __name__ == "__main__":
    print("\nSMART HOME AI SYSTEM RUNNING...\n")

    bfs("Home")
    dfs("Home")
    dls("Home", 2)
    ucs("Home", "Light")
    iddfs("Home", 3)
    bidirectional("Home", "Light")

    gbfs("Home", "Light")
    a_star("Home", "Light")
    rbfs("Home", "Light")

    hill_climbing()
    simulated_annealing()
    genetic()

    minimax(3, True)
    csp()
    fol()

    evaluate()