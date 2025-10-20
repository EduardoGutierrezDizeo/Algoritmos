import random
import time
import tracemalloc
from collections import deque

def generate_graph(n, edge_factor=3, seed=None):
    """
    Genera un grafo aleatorio no dirigido con n nodos.
    edge_factor: controla la densidad del grafo (n * edge_factor aristas aprox).
    """
    if seed is not None:
        random.seed(seed)
    graph = {i: [] for i in range(n)}
    for _ in range(n * edge_factor):
        u = random.randint(0, n - 1)
        v = random.randint(0, n - 1)
        if u != v and v not in graph[u]:
            graph[u].append(v)
            graph[v].append(u)
    return graph

def bfs_instrumented(graph, start=0):
    """BFS con métricas:
       - tiempo en milisegundos
       - comparaciones (nodos visitados)
       - intercambios (nodos agregados a la cola)
       - memoria usada (KB)
    """
    tracemalloc.start()
    start_ns = time.perf_counter_ns()

    visited = set()
    queue = deque([start])
    visited.add(start)
    comparisons = 0
    enqueued = 1  # empezamos con el nodo inicial

    while queue:
        node = queue.popleft()
        comparisons += 1  # visitar un nodo

        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
                enqueued += 1

    end_ns = time.perf_counter_ns()
    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    tiempo_ms = (end_ns - start_ns) / 1_000_000
    memoria_kb = peak / 1024.0

    return tiempo_ms, comparisons, enqueued, memoria_kb

# ----------- PRUEBAS -----------
n_values = [100, 500, 1000]

print(f"{'n_nodos':>10} {'tiempo_ms':>12} {'visitados':>12} {'en_colados':>15} {'memoria_kb':>15}")
for n in n_values:
    graph = generate_graph(n, edge_factor=3, seed=42)
    tiempo_ms, visitados, en_colados, memoria = bfs_instrumented(graph, start=0)
    print(f"{n:10d} {tiempo_ms:12.3f} {visitados:12d} {en_colados:15d} {memoria:15.3f}")
