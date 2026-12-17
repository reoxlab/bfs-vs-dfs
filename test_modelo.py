"""Tests de bfs-vs-dfs: ambos llegan; BFS da la ruta con menos calles.

Se corren con ``python3 -m pytest test_modelo.py`` o directamente con
``python3 test_modelo.py`` (sin pytest) desde esta carpeta.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from modelo import medir

_MEDICION = None


def medicion():
    """Devuelve la medición compartida, calculándola una sola vez."""
    global _MEDICION
    if _MEDICION is None:
        _MEDICION = medir()
    return _MEDICION

def test_ambos_llegan():
    """BFS y DFS alcanzan el Estadio Morelos desde la Catedral."""
    m = medicion()
    for res in (m["bfs"], m["dfs"]):
        assert res["ruta"][0] == m["origen"]
        assert res["ruta"][-1] == m["destino"]


def test_bfs_ruta_minima_en_calles():
    """La ruta BFS tiene igual o menos calles que la de DFS y es óptima."""
    m = medicion()
    assert len(m["bfs"]["ruta"]) <= len(m["dfs"]["ruta"])
    assert m["bfs"]["capas"] == len(m["bfs"]["ruta"]) - 1


def test_rutas_son_calles_reales():
    """Cada paso de ambas rutas es una calle dirigida real."""
    m = medicion()
    calles = set()
    for a, b, _, unico in m["aristas_vista"]:
        calles.add((a, b))
        if not unico:
            calles.add((b, a))
    for res in (m["bfs"], m["dfs"]):
        for par in zip(res["ruta"], res["ruta"][1:]):
            assert par in calles

if __name__ == "__main__":
    for nombre, funcion in sorted(globals().items()):
        if nombre.startswith("test_"):
            funcion()
            print(f"OK {nombre}")
    print("todos los tests en verde")
