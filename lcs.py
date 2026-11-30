"""
Práctica: Subsecuencia Común más Larga (LCS)

Implementa tres versiones:
A) Recursiva directa, sin memorización.
B) Divide y vencerás de Hirschberg.
C) Programación dinámica tabular.
"""

import sys


# ------------------------------------------------------------
# Versión A: recursiva directa
# Complejidad temporal: O(2^n) en el peor caso.
# Complejidad espacial: O(n + m) por la pila de recursión.
# ------------------------------------------------------------

def lcs_recursiva(a: str, b: str) -> str:
    if not a or not b:
        return ""

    if a[-1] == b[-1]:
        return lcs_recursiva(a[:-1], b[:-1]) + a[-1]

    opcion_1 = lcs_recursiva(a[:-1], b)
    opcion_2 = lcs_recursiva(a, b[:-1])

    if len(opcion_1) >= len(opcion_2):
        return opcion_1

    return opcion_2


# ------------------------------------------------------------
# Versión B: Hirschberg, divide y vencerás
# Calcula la LCS en O(n * m) tiempo y O(min(n, m)) memoria.
# ------------------------------------------------------------

def _lcs_lengths(a: str, b: str):
    """
    Devuelve la última fila de la tabla de longitudes LCS.
    Solo conserva dos filas para reducir memoria.
    """
    previa = [0] * (len(b) + 1)
    actual = [0] * (len(b) + 1)

    for i in range(1, len(a) + 1):
        for j in range(1, len(b) + 1):
            if a[i - 1] == b[j - 1]:
                actual[j] = previa[j - 1] + 1
            else:
                actual[j] = max(actual[j - 1], previa[j])

        previa, actual = actual, previa

    return previa


def _hirschberg(a: str, b: str) -> str:
    if not a or not b:
        return ""

    if len(a) == 1:
        return a if a in b else ""

    if len(b) == 1:
        return b if b in a else ""

    mitad_a = len(a) // 2
    primera_parte = a[:mitad_a]
    segunda_parte = a[mitad_a:]

    longitudes_izquierda = _lcs_lengths(primera_parte, b)
    longitudes_derecha = _lcs_lengths(segunda_parte[::-1], b[::-1])

    mejor_corte = 0
    mejor_valor = -1

    for j in range(len(b) + 1):
        valor = longitudes_izquierda[j] + longitudes_derecha[len(b) - j]

        if valor > mejor_valor:
            mejor_valor = valor
            mejor_corte = j

    izquierda = _hirschberg(primera_parte, b[:mejor_corte])
    derecha = _hirschberg(segunda_parte, b[mejor_corte:])

    return izquierda + derecha


def lcs_hirschberg(a: str, b: str) -> str:
    # Optimización: Hirschberg usa menos memoria si la segunda cadena es la más corta.
    if len(a) < len(b):
        return _hirschberg(b, a)

    return _hirschberg(a, b)


# ------------------------------------------------------------
# Versión C: programación dinámica tabular
# Complejidad temporal: O(n * m).
# Complejidad espacial: O(n * m).
# ------------------------------------------------------------

def lcs_dinamica(a: str, b: str) -> str:
    n = len(a)
    m = len(b)

    tabla = [[0] * (m + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        for j in range(1, m + 1):
            if a[i - 1] == b[j - 1]:
                tabla[i][j] = tabla[i - 1][j - 1] + 1
            else:
                tabla[i][j] = max(tabla[i - 1][j], tabla[i][j - 1])

    # Reconstrucción de la subsecuencia desde la celda final.
    resultado = []
    i = n
    j = m

    while i > 0 and j > 0:
        if a[i - 1] == b[j - 1]:
            resultado.append(a[i - 1])
            i -= 1
            j -= 1
        elif tabla[i - 1][j] >= tabla[i][j - 1]:
            i -= 1
        else:
            j -= 1

    return "".join(reversed(resultado))