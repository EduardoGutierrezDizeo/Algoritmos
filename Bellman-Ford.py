import random
import time
import tracemalloc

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

def bellman_ford_instrumented(graph, start=0):
    """Bellman-Ford con métricas:
       - tiempo en milisegundos
       - comparaciones (evaluaciones de aristas)
       - intercambios (actualizaciones de distancia)
       - memoria usada (KB)
    """
    tracemalloc.start()
    start_ns = time.perf_counter_ns()

    n = len(graph)
    distances = {node: float('inf') for node in graph}
    distances[start] = 0
    comparisons = 0
    updates = 0

    # Recorremos todas las aristas N-1 veces
    for _ in range(n - 1):
        for u in graph:
            for v, w in graph[u]:
                comparisons += 1
                if distances[u] + w < distances[v]:
                    distances[v] = distances[u] + w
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
    tiempo_ms, comparaciones, updates, memoria = bellman_ford_instrumented(graph, start=0)
    print(f"{n:10d} {tiempo_ms:12.3f} {comparaciones:15d} {updates:18d} {memoria:15.3f}")
