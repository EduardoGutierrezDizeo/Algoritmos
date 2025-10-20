import random
import time
import tracemalloc

def generate_dag(n, edge_factor=3, max_weight=20, seed=None):
    """
    Genera un grafo acíclico dirigido (DAG) ponderado.
    Los nodos solo apuntan a otros con índice mayor, garantizando que no haya ciclos.
    """
    if seed is not None:
        random.seed(seed)
    graph = {i: [] for i in range(n)}
    for _ in range(n * edge_factor):
        u = random.randint(0, n - 2)
        v = random.randint(u + 1, n - 1)
        w = random.randint(1, max_weight)
        graph[u].append((v, w))
    return graph

def topological_sort(graph):
    """Devuelve una ordenación topológica de los nodos."""
    visited = set()
    stack = []

    def dfs(node):
        visited.add(node)
        for neighbor, _ in graph[node]:
            if neighbor not in visited:
                dfs(neighbor)
        stack.append(node)

    for node in graph:
        if node not in visited:
            dfs(node)
    stack.reverse()
    return stack

def dag_shortest_path_instrumented(graph, start=0):
    """Camino mínimo en DAG con métricas:
       - tiempo en milisegundos
       - comparaciones (evaluaciones de aristas)
       - intercambios (actualizaciones de distancia)
       - memoria usada (KB)
    """
    tracemalloc.start()
    start_ns = time.perf_counter_ns()

    n = len(graph)
    order = topological_sort(graph)
    distances = {node: float('inf') for node in graph}
    distances[start] = 0
    comparisons = 0
    updates = 0

    for node in order:
        if distances[node] != float('inf'):
            for neighbor, weight in graph[node]:
                comparisons += 1
                if distances[node] + weight < distances[neighbor]:
                    distances[neighbor] = distances[node] + weight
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
    dag = generate_dag(n, edge_factor=3, seed=42)
    tiempo_ms, comparaciones, updates, memoria = dag_shortest_path_instrumented(dag, start=0)
    print(f"{n:10d} {tiempo_ms:12.3f} {comparaciones:15d} {updates:18d} {memoria:15.3f}")
