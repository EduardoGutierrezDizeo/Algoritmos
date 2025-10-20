import random
import time
import tracemalloc
import heapq

def generate_weighted_graph(n, edge_factor=3, max_weight=20, seed=None):
    """
    Genera un grafo dirigido ponderado con n nodos.
    edge_factor controla cuántas aristas promedio tendrá cada nodo.
    """
    if seed is not None:
        random.seed(seed)
    graph = {i: [] for i in range(n)}
    for _ in range(n * edge_factor):
        u = random.randint(0, n - 1)
        v = random.randint(0, n - 1)
        if u != v:
            w = random.randint(1, max_weight)
            graph[u].append((v, w))
    return graph

def dijkstra_instrumented(graph, start=0):
    """Dijkstra con métricas:
       - tiempo en milisegundos
       - comparaciones (nodos extraídos del heap)
       - intercambios (actualizaciones de distancias)
       - memoria usada (KB)
    """
    tracemalloc.start()
    start_ns = time.perf_counter_ns()

    n = len(graph)
    distances = {node: float('inf') for node in graph}
    distances[start] = 0
    visited = set()
    heap = [(0, start)]
    comparisons = 0
    updates = 0

    while heap:
        current_distance, node = heapq.heappop(heap)
        comparisons += 1

        if node in visited:
            continue
        visited.add(node)

        for neighbor, weight in graph[node]:
            new_dist = current_distance + weight
            if new_dist < distances[neighbor]:
                distances[neighbor] = new_dist
                heapq.heappush(heap, (new_dist, neighbor))
                updates += 1

    end_ns = time.perf_counter_ns()
    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    tiempo_ms = (end_ns - start_ns) / 1_000_000
    memoria_kb = peak / 1024.0

    return tiempo_ms, comparisons, updates, memoria_kb

# ----------- PRUEBAS -----------
n_values = [100, 500, 1000]

print(f"{'n_nodos':>10} {'tiempo_ms':>12} {'comparaciones':>15} {'actualizaciones':>18} {'memoria_kb':>15}")
for n in n_values:
    graph = generate_weighted_graph(n, edge_factor=3, seed=42)
    tiempo_ms, comparaciones, updates, memoria = dijkstra_instrumented(graph, start=0)
    print(f"{n:10d} {tiempo_ms:12.3f} {comparaciones:15d} {updates:18d} {memoria:15.3f}")
