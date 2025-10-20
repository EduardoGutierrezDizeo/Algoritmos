import random
import time
import tracemalloc

def generate_list(n, seed=None):
    if seed is not None:
        random.seed(seed)
    return [random.randint(0, n*10) for _ in range(n)]

def bubble_sort_instrumented(arr):
    """Bubble Sort con métricas:
       - tiempo en milisegundos
       - comparaciones
       - intercambios
       - memoria usada (KB)
    """
    tracemalloc.start()
    start_ns = time.perf_counter_ns()

    a = list(arr)
    n = len(a)
    comparisons = 0
    swaps = 0

    for i in range(n):
        # Últimos i elementos ya están ordenados
        for j in range(0, n - i - 1):
            comparisons += 1
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                swaps += 1

    end_ns = time.perf_counter_ns()
    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    tiempo_ms = (end_ns - start_ns) / 1_000_000
    memoria_kb = peak / 1024.0

    return tiempo_ms, comparisons, swaps, memoria_kb

# ----------- PRUEBAS -----------
n_values = [100, 500, 1000]

print(f"{'n_elementos':>12} {'tiempo_ms':>12} {'comparaciones':>15} {'intercambios':>15} {'memoria_kb':>15}")
for n in n_values:
    lst = generate_list(n, seed=42)
    tiempo_ms, comparaciones, intercambios, memoria = bubble_sort_instrumented(lst)
    print(f"{n:12d} {tiempo_ms:12.3f} {comparaciones:15d} {intercambios:15d} {memoria:15.3f}")
