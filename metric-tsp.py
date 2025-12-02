import math
import heapq
import itertools

# 1. Função para calcular MST usando Prim
def prim_mst(dist):
    n = len(dist)
    in_mst = [False] * n
    key = [float('inf')] * n
    parent = [-1] * n
    key[0] = 0
    
    pq = [(0, 0)]  
    
    while pq:
        k, u = heapq.heappop(pq)
        if in_mst[u]:
            continue
        
        in_mst[u] = True
        
        for v in range(n):
            if not in_mst[v] and dist[u][v] < key[v]:
                key[v] = dist[u][v]
                parent[v] = u
                heapq.heappush(pq, (key[v], v))
    
    return parent

# 2. Construir lista de adjacência da MST
def build_adj(parent):
    n = len(parent)
    adj = [[] for _ in range(n)]
    
    for v, p in enumerate(parent):
        if p != -1:
            adj[v].append(p)
            adj[p].append(v)
    
    return adj

# 3. DFS preorder
def dfs_preorder(adj, start=0):
    visited = [False] * len(adj)
    order = []
    
    def dfs(u):
        visited[u] = True
        order.append(u)
        for v in adj[u]:
            if not visited[v]:
                dfs(v)
    
    dfs(start)
    return order

# 4. Custo do ciclo
def tour_cost(order, dist):
    cost = 0
    for i in range(len(order) - 1):
        cost += dist[order[i]][order[i+1]]
    cost += dist[order[-1]][order[0]] 
    return cost


# 5. Algoritmo 2-Approx para Metric TSP
def metric_tsp_2approx(dist):
    parent = prim_mst(dist)
    adj = build_adj(parent)
    preorder = dfs_preorder(adj, start=0)
    
    cycle = preorder[:]  
    cost = tour_cost(cycle, dist)
    
    return cycle + [cycle[0]], cost

# 6. Função exata por força bruta para comparar (n <= 10)
def tsp_bruteforce(dist):
    n = len(dist)
    vertices = list(range(1, n)) 
    best_cost = float('inf')
    best_order = None
    
    for perm in itertools.permutations(vertices):
        order = [0] + list(perm)
        cost = tour_cost(order, dist)
        
        if cost < best_cost:
            best_cost = cost
            best_order = order[:]
    
    return best_order + [best_order[0]], best_cost

# 7. Exemplo de uso
if __name__ == "__main__":
    dist = [
        [0, 10, 15, 20],
        [10, 0, 35, 25],
        [15, 35, 0, 30],
        [20, 25, 30, 0]
    ]
    
    approx_tour, approx_cost = metric_tsp_2approx(dist)
    
    print("2-Approx via MST:")
    print("Caminho:", approx_tour)
    print("Custo aproximado:", approx_cost)

    optimal_tour, optimal_cost = tsp_bruteforce(dist)
    print("\nÓtimo (força bruta):")
    print("Caminho:", optimal_tour)
    print("Custo ótimo:", optimal_cost)

    print("\nRazão (aprox / ótimo):", approx_cost / optimal_cost)
