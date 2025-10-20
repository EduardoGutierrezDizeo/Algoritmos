import random
import time
import tracemalloc

def generate_list(n, seed=None):
    if seed is not None:
        random.seed(seed)
    return [random.randint(0, n*10) for _ in range(n)]

# Variables globales para métricas
comparisons = 0
swaps = 0

def heapify(arr, n, i):
    """Convierte un subárbol con raíz en i en un heap válido."""
    global comparisons, swaps
    largest = i
    left = 2 * i + 1
    right = 2 * i + 2

    # Comparar hijo izquierdo
    if left < n:
        comparisons += 1
        if arr[left] > arr[largest]:
            largest = left

    # Comparar hijo derecho
    if right < n:
        comparisons += 1
        if arr[right] > arr[largest]:
            largest = right

    # Si el mayor no es la raíz, intercambiar y continuar heapify
    if largest != i:
        arr[i], arr[largest] = arr[largest], arr[i]
        swaps += 1
        heapify(arr, n, largest)

def heap_sort_instrumented(arr):
    """Heap Sort con métricas:
       - tiempo en milisegundos
       - comparaciones
       - intercambios
       - memoria usada (KB)
    """
    global comparisons, swaps
    comparisons = 0
    swaps = 0

    a = list(arr)
    n = len(a)

    tracemalloc.start()
    start_ns = time.perf_counter_ns()

    # Construir heap máximo
    for i in range(n // 2 - 1, -1, -1):
        heapify(a, n, i)

    # Extraer elementos del heap uno por uno
    for i in range(n - 1, 0, -1):
        a[0], a[i] = a[i], a[0]  # mover la raíz (máximo) al final
        swaps += 1
        heapify(a, i, 0)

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
    tiempo_ms, comparaciones, intercambios, memoria = heap_sort_instrumented(lst)
    print(f"{n:12d} {tiempo_ms:12.3f} {comparaciones:15d} {intercambios:15d} {memoria:15.3f}")
