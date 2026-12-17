#!/usr/bin/env python3
"""BFS contra DFS en las calles reales de Morelia (Reox Lab).

Mismo origen y destino (Catedral → Estadio Morelos), sin pesos: cada
calle vale un paso. BFS se expande por capas, como una onda, y garantiza
la ruta con menos calles; DFS se mete como serpiente hasta el fondo
antes de retroceder y puede llegar por un rodeo enorme. Se mide cuántos
cruces visita cada uno hasta hallar el destino.

Al ejecutarse imprime las cifras medidas y las guarda en cifras.json.
"""

import json
import sys
from collections import deque
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from grafo import adyacencia, cargar_grafo, nodo_mas_cercano

CATEDRAL = (19.7026, -101.1949)
ESTADIO_MORELOS = (19.7328, -101.1819)


def bfs(ady, origen, destino):
    """Búsqueda en anchura: expande por capas de calles desde el origen.

    Parámetros: adyacencia dirigida, origen y destino.
    Devuelve: dict con orden de visita, calles exploradas en orden,
    ruta hallada (menos calles posible) y capas hasta el destino.
    """
    previo = {origen: None}
    capas = {origen: 0}
    orden, exploradas = [], []
    cola = deque([origen])
    while cola:
        nodo = cola.popleft()
        orden.append(nodo)
        if nodo == destino:
            break
        for vecino, _ in ady[nodo]:
            exploradas.append((nodo, vecino))
            if vecino not in previo:
                previo[vecino] = nodo
                capas[vecino] = capas[nodo] + 1
                cola.append(vecino)
    return {"orden": orden, "exploradas": exploradas,
            "ruta": _ruta(previo, destino), "capas": capas.get(destino)}


def dfs(ady, origen, destino):
    """Búsqueda en profundidad iterativa: serpiente hasta el fondo.

    Parámetros: adyacencia dirigida, origen y destino.
    Devuelve: dict con orden de visita, calles exploradas en orden,
    ruta hallada y profundidad máxima alcanzada en la pila.
    """
    previo = {origen: None}
    orden, exploradas, visitados = [], [], set()
    pila = [origen]
    profundidad_max = 0
    while pila:
        nodo = pila.pop()
        if nodo in visitados:
            continue
        visitados.add(nodo)
        orden.append(nodo)
        profundidad_max = max(profundidad_max, len(orden))
        if nodo == destino:
            break
        for vecino, _ in ady[nodo]:
            exploradas.append((nodo, vecino))
            if vecino not in previo:
                previo[vecino] = nodo
                pila.append(vecino)
    return {"orden": orden, "exploradas": exploradas,
            "ruta": _ruta(previo, destino),
            "profundidad_max": profundidad_max}


def _ruta(previo, destino):
    """Reconstruye la ruta origen→destino desde los predecesores.

    Parámetros: dict de predecesores y destino.
    Devuelve: lista de nodos de la ruta (vacía si no se alcanzó).
    """
    if destino not in previo:
        return []
    ruta, nodo = [], destino
    while nodo is not None:
        ruta.append(nodo)
        nodo = previo[nodo]
    return ruta[::-1]


def medir():
    """Corre BFS y DFS de la Catedral al Estadio Morelos y mide todo.

    Devuelve: dict con nodos, vista, paneles de animación y resultados
    de cada búsqueda para cifras y tests.
    """
    nodos, aristas = cargar_grafo()
    ady = adyacencia(nodos, aristas, dirigida=True)
    origen = nodo_mas_cercano(nodos, *CATEDRAL)[0]
    destino = nodo_mas_cercano(nodos, *ESTADIO_MORELOS)[0]
    res_bfs = bfs(ady, origen, destino)
    res_dfs = dfs(ady, origen, destino)

    marcas = [(origen, "Catedral", "blanco", 13),
              (destino, "Estadio Morelos", "vino", 13)]
    paneles = [
        {"nombre": "BFS · por capas",
         "segmentos": [(a, b, "dorado", 3) for a, b in res_bfs["exploradas"]],
         "marcas": marcas, "rutas": [(res_bfs["ruta"], "vino")],
         "contador": {"plantilla": "{v} cruces visitados", "inicio": 0,
                      "fin": len(res_bfs["orden"])}},
        {"nombre": "DFS · como serpiente",
         "segmentos": [(a, b, "teal", 3) for a, b in res_dfs["exploradas"]],
         "marcas": marcas, "rutas": [(res_dfs["ruta"], "vino")],
         "contador": {"plantilla": "{v} cruces visitados", "inicio": 0,
                      "fin": len(res_dfs["orden"])}},
    ]
    ids_vista = set(res_bfs["orden"]) | set(res_dfs["orden"]) | {origen, destino}
    return {
        "nodos": nodos, "aristas_vista": aristas,
        "recuadro_ids": list(ids_vista), "paneles": paneles,
        "origen": origen, "destino": destino,
        "bfs": res_bfs, "dfs": res_dfs,
    }


def cifras(medicion):
    """Extrae las cifras publicables de una medición.

    Parámetros: el dict de ``medir``.
    Devuelve: dict JSON-serializable con cruces visitados, calles de
    cada ruta, capas de BFS y profundidad de DFS.
    """
    b, d = medicion["bfs"], medicion["dfs"]
    return {
        "visitados_bfs": len(b["orden"]),
        "visitados_dfs": len(d["orden"]),
        "calles_ruta_bfs": len(b["ruta"]) - 1,
        "calles_ruta_dfs": len(d["ruta"]) - 1,
        "capas_bfs": b["capas"],
        "profundidad_max_dfs": d["profundidad_max"],
        "cociente_visitados": len(b["orden"]) / max(len(d["orden"]), 1),
    }


def main():
    """Mide, guarda cifras.json junto a este archivo e imprime el resumen."""
    datos = cifras(medir())
    ruta = Path(__file__).resolve().parent / "cifras.json"
    ruta.write_text(json.dumps(datos, indent=2, ensure_ascii=False))
    print(f"BFS: {datos['visitados_bfs']} cruces, ruta de "
          f"{datos['calles_ruta_bfs']} calles, {datos['capas_bfs']} capas")
    print(f"DFS: {datos['visitados_dfs']} cruces, ruta de "
          f"{datos['calles_ruta_dfs']} calles, profundidad "
          f"{datos['profundidad_max_dfs']}")


if __name__ == "__main__":
    main()
