"""
Pruebas básicas de corrección para las tres versiones.
Ejecución:
    python3 test_lcs.py
"""

from lcs import lcs_recursiva, lcs_hirschberg, lcs_dinamica


def es_subsecuencia(cadena, subsecuencia):
    indice = 0

    for caracter in cadena:
        if indice < len(subsecuencia) and caracter == subsecuencia[indice]:
            indice += 1

    return indice == len(subsecuencia)


CASOS = [
    ("ABCBDAB", "BDCABA"),
    ("AGGTAB", "GXTXAYB"),
    ("", "ABC"),
    ("ABC", ""),
    ("AAAA", "AAAA"),
    ("ABC", "DEF"),
]

funciones = [
    lcs_recursiva,
    lcs_hirschberg,
    lcs_dinamica,
]

for a, b in CASOS:
    resultados = [funcion(a, b) for funcion in funciones]
    longitudes = [len(resultado) for resultado in resultados]

    assert len(set(longitudes)) == 1, f"Longitudes distintas para {a}, {b}: {longitudes}"

    for resultado in resultados:
        assert es_subsecuencia(a, resultado), f"Resultado inválido para A: {resultado}"
        assert es_subsecuencia(b, resultado), f"Resultado inválido para B: {resultado}"

    print(f"LCS('{a}', '{b}') = '{resultados[0]}' con longitud {longitudes[0]}")

print("Todas las pruebas han pasado correctamente.")