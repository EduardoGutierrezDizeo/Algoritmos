import random
import time
import tracemalloc

def generate_list(n, seed=None):
    if seed is not None:
        random.seed(seed)
    return [random.randint(0, n*10) for _ in range(n)]

# Variables globales para contar comparaciones e intercambios
comparisons = 0
swaps = 0

def quick_sort(arr, low, high):
    """Implementación recursiva de Quick Sort."""
    global comparisons, swaps
    if low < high:
        p = partition(arr, low, high)
        quick_sort(arr, low, p - 1)
        quick_sort(arr, p + 1, high)

def partition(arr, low, high):
    """Particiona el arreglo alrededor del pivote."""
    global comparisons, swaps
    pivot = arr[high]
    i = low - 1
    for j in range(low, high):
        comparisons += 1
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
            swaps += 1
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    swaps += 1
    return i + 1

def quick_sort_instrumented(arr):
    """Quick Sort con métricas de rendimiento."""
    global comparisons, swaps
    comparisons = 0
    swaps = 0

    a = list(arr)
    tracemalloc.start()
    start_ns = time.perf_counter_ns()

    quick_sort(a, 0, len(a) - 1)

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
    tiempo_ms, comparaciones, intercambios, memoria = quick_sort_instrumented(lst)
    print(f"{n:12d} {tiempo_ms:12.3f} {comparaciones:15d} {intercambios:15d} {memoria:15.3f}")
