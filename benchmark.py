import random
import time
import tracemalloc

from lcs import lcs_recursiva, lcs_hirschberg, lcs_dinamica

ALFABETO = "ABCD"
PAREJAS = [(100, 100), (250, 250), (500, 500), (1000, 1000), (1500, 1500)]
LIMITE_RECURSIVA = 18

try:
    import resource

    def rss_kb():
        return f"{resource.getrusage(resource.RUSAGE_SELF).ru_maxrss:.0f}"
except ImportError:
    def rss_kb():
        return "N/D"


def generar(n):
    return "".join(random.choice(ALFABETO) for _ in range(n))


def medir(f, a, b):
    tracemalloc.start()
    t0 = time.process_time()
    try:
        r = f(a, b)
        t1 = time.process_time()
        _, maxima = tracemalloc.get_traced_memory()
        tracemalloc.stop()
        return r, t1 - t0, maxima / 1024, "OK"
    except RecursionError:
        tracemalloc.stop()
        return None, None, None, "LIMITE DE RECURSION"


def main():
    random.seed(42)
    print("Longitud_A;Longitud_B;Algoritmo;Tiempo_CPU_s;Memoria_Python_KB;Memoria_RSS_KB;Longitud_LCS;Estado")
    for la, lb in PAREJAS:
        a, b = generar(la), generar(lb)
        algoritmos = [
            ("A - Recursiva directa", lcs_recursiva, la <= LIMITE_RECURSIVA),
            ("B - Hirschberg", lcs_hirschberg, True),
            ("C - Programacion dinamica", lcs_dinamica, True),
        ]
        for nombre, f, ejecutable in algoritmos:
            if not ejecutable:
                print(f"{la};{lb};{nombre};;;{rss_kb()};;NO EJECUTABLE EN TIEMPO RAZONABLE")
                continue
            r, t, mem, estado = medir(f, a, b)
            if estado != "OK":
                print(f"{la};{lb};{nombre};;;{rss_kb()};;{estado}")
                continue
            print(f"{la};{lb};{nombre};{t:.6f};{mem:.2f};{rss_kb()};{len(r)};OK")


def main_recursiva():
    random.seed(7)
    print()
    print("Longitud;Algoritmo;Tiempo_CPU_s;Memoria_Python_KB;Longitud_LCS")
    for n in [8, 10, 12, 14, 16, 18]:
        a, b = generar(n), generar(n)
        for nombre, f in [("A - Recursiva", lcs_recursiva),
                          ("B - Hirschberg", lcs_hirschberg),
                          ("C - Dinamica", lcs_dinamica)]:
            r, t, mem, estado = medir(f, a, b)
            print(f"{n};{nombre};{t:.6f};{mem:.2f};{len(r)}")


if __name__ == "__main__":
    main()
    main_recursiva()