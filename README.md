# BFS contra DFS en Morelia: onda contra serpiente — Reox Lab

Vídeo corto de la serie **Algoritmos en Morelia**: Búsqueda en anchura contra búsqueda en profundidad, Catedral → Estadio Morelos sin pesos: cada calle vale un paso.

## Cifras medidas

- BFS: **16 606 cruces** visitados, ruta de **86 calles** (86 capas)
- DFS: **8 762 cruces** visitados, ruta de **4 278 calles**

## Cómo correr

```sh
python3 modelo.py       # mide e imprime las cifras (cifras.json)
python3 test_modelo.py  # tests del modelo
python3 render.py       # vídeo 1080×1920, 45 s (necesita ffmpeg y PIL)
```

El grafo vial (`datos/morelia.json.gz`, 64 115 nodos y 77 782 tramos) se
descargó de OpenStreetMap con `descargar_grafo.py` (Overpass API) y se
reutiliza en toda la serie. La música es el tema propio de Reox Lab
(CC0 1.0), variante «épica» derivada del slug.

## Datos y licencias

Calles © colaboradores de OpenStreetMap, licencia ODbL.
Código y vídeo: Reox Lab. Simulado con Python.
