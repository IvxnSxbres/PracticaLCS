# Práctica: Subsecuencia Común más Larga (LCS)

Diseño Avanzado de Algoritmos - Actividad 1.

Implementa y compara tres algoritmos para calcular la subsecuencia común más larga (LCS) de dos cadenas:

- **A. Recursiva directa**, sin memorización.
- **B. Divide y vencerás de Hirschberg**.
- **C. Programación dinámica tabular**.

## Requisitos

- Python 3.8 o superior (probado con Python 3.12).
- Sin dependencias externas ni librerías específicas de LCS.
- `make` (opcional). En Windows se instala con `winget install ezwinports.make`.

## Ejecución (un único comando)

Desde la carpeta del proyecto:

```bash
make test        # pruebas de corrección
make benchmark   # experimentos de tiempo y memoria
make all         # ambos, en orden
```

El `Makefile` es compatible con Windows (usa `py`) y con Linux/macOS (usa `python3`).

### Alternativa sin `make`

Windows (PowerShell):

```powershell
py test_lcs.py
py benchmark.py
```

Linux / macOS:

```bash
python3 test_lcs.py
python3 benchmark.py
```

Para guardar los resultados en un CSV (PowerShell):

```powershell
py benchmark.py | Out-File -Encoding utf8 resultados.csv
```

## Estructura

| Archivo | Descripción |
|---|---|
| `lcs.py` | Implementación de las tres versiones. |
| `test_lcs.py` | Pruebas de corrección (6 casos). |
| `benchmark.py` | Experimentos de tiempo de CPU y memoria. |
| `Makefile` | Atajos `make test`, `make benchmark`, `make all` y `make clean`. |
| `resultados.csv` | Resultados de una ejecución real. |

## Complejidad

| Versión | Tiempo | Memoria |
|---|---|---|
| A. Recursiva directa | O(2^(n+m)) en el peor caso | O(n+m) |
| B. Hirschberg | O(n·m) | O(min(n,m)) |
| C. Programación dinámica | O(n·m) | O(n·m) |

## Experimentos

- **Cadenas largas (B y C):** cinco parejas de longitud 100, 250, 500, 1.000 y 1.500, con alfabeto `ABCD` y semilla 42.
- **Cadenas cortas (A, B y C):** longitudes 8, 10, 12, 14, 16 y 18, con semilla 7.
- **Medidas:** tiempo de CPU con `time.process_time()` y memoria máxima con `tracemalloc`.

La versión A es exponencial, así que con 100 o más símbolos se indica como "no ejecutable en tiempo razonable". Con 18 símbolos tarda entre 35 y 42 s en un equipo con Windows.

## Notas

- En Windows el reloj tiene una resolución de unos 15,6 ms, por lo que `0.000000` s significa "inferior a la resolución".
- Los tiempos varían entre ejecuciones; la memoria medida con `tracemalloc` es determinista.
- La columna de memoria RSS solo está disponible en Linux/macOS (aparece `N/D` en Windows).
- El benchmark completo tarda unos 1-2 minutos, sobre todo por la versión recursiva con 18 símbolos.