import random
import time
import tracemalloc

def generate_list(n, seed=None):
    if seed is not None:
        random.seed(seed)
    return [random.randint(0, n*10) for _ in range(n)]

# Variables globales para contar comparaciones e intercambios
comparisons = 0
moves = 0

def merge_sort(arr):
    """Implementación recursiva de Merge Sort."""
    global comparisons, moves
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    return merge(left, right)

def merge(left, right):
    """Fusión de dos listas ordenadas."""
    global comparisons, moves
    result = []
    i = j = 0

    while i < len(left) and j < len(right):
        comparisons += 1
        if left[i] <= right[j]:
            result.append(left[i])
            moves += 1
            i += 1
        else:
            result.append(right[j])
            moves += 1
            j += 1

    # Agregar los elementos restantes
    while i < len(left):
        result.append(left[i])
        moves += 1
        i += 1
    while j < len(right):
        result.append(right[j])
        moves += 1
        j += 1

    return result

def merge_sort_instrumented(arr):
    """Merge Sort con métricas de rendimiento."""
    global comparisons, moves
    comparisons = 0
    moves = 0

    tracemalloc.start()
    start_ns = time.perf_counter_ns()

    merge_sort(list(arr))

    end_ns = time.perf_counter_ns()
    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    tiempo_ms = (end_ns - start_ns) / 1_000_000
    memoria_kb = peak / 1024.0

    return tiempo_ms, comparisons, moves, memoria_kb

# ----------- PRUEBAS -----------
n_values = [100, 500, 1000]

print(f"{'n_elementos':>12} {'tiempo_ms':>12} {'comparaciones':>15} {'intercambios':>15} {'memoria_kb':>15}")
for n in n_values:
    lst = generate_list(n, seed=42)
    tiempo_ms, comparaciones, intercambios, memoria = merge_sort_instrumented(lst)
    print(f"{n:12d} {tiempo_ms:12.3f} {comparaciones:15d} {intercambios:15d} {memoria:15.3f}")
