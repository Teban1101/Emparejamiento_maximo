# Emparejamiento Máximo en Grafos Bipartitos

Este programa encuentra el **emparejamiento máximo** en un grafo bipartito utilizando el algoritmo de **Hopcroft-Karp**.

## ¿Qué hace el programa?

El programa:
1. Lee un grafo no dirigido desde la entrada estándar
2. Verifica si el grafo es bipartito (puede ser dividido en dos conjuntos donde no hay aristas dentro del mismo conjunto)
3. Encuentra el emparejamiento máximo usando el algoritmo Hopcroft-Karp
4. Muestra el tamaño del emparejamiento y las aristas que lo forman

## ¿Qué es un emparejamiento máximo?

Un **emparejamiento** es un conjunto de aristas donde ningún vértice aparece más de una vez. Un **emparejamiento máximo** es el emparejamiento con el mayor número posible de aristas.

## Formato de entrada

```
N M
u1 v1
u2 v2
...
uM vM
```

Donde:
- `N`: Número de vértices (nodos) en el grafo
- `M`: Número de aristas (conexiones) en el grafo
- `ui vi`: Cada línea representa una arista entre los vértices `ui` y `vi`

**Nota:** Los vértices están numerados desde 0 hasta N-1.

## Formato de salida

```
Tamaño del emparejamiento máximo: X
Aristas del emparejamiento (u v):
u1 v1
u2 v2
...
```

## Cómo usar el programa

### Opción 1: Desde archivo
```powershell
python empa_max.py < entrada.txt
```

### Opción 2: Entrada manual
```powershell
python empa_max.py
```

## Ejemplo de uso

### Entrada:
```
6 7
0 3
1 3
1 4
2 4
2 5
0 4
1 5
```

### Salida:
```
Tamaño del emparejamiento máximo: 3
Aristas del emparejamiento (u v):
0 3
1 4
2 5
```

### Explicación del ejemplo:
- Tenemos 6 vértices (0, 1, 2, 3, 4, 5) y 7 aristas
- El grafo se puede dividir en dos conjuntos: L = {0, 1, 2} y R = {3, 4, 5}
- El emparejamiento máximo tiene 3 aristas: (0,3), (1,4), (2,5)
- Cada vértice aparece exactamente una vez en el emparejamiento

## Casos especiales

### Grafo no bipartito:
Si el grafo no es bipartito, el programa mostrará:
```
Error: El grafo no es bipartito (conflicto de coloreo).
```

### Grafo vacío:
Si no hay aristas, el emparejamiento será de tamaño 0.

## Complejidad

- **Tiempo:** O(E × √V), donde E es el número de aristas y V el número de vértices
- **Espacio:** O(V + E)

## Algoritmo utilizado

El programa implementa el **algoritmo de Hopcroft-Karp**, que es uno de los algoritmos más eficientes para encontrar emparejamientos máximos en grafos bipartitos.

## Autor
Juan Esteban Pineros Barrera