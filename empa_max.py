
from collections import deque, defaultdict
import sys
def leer_entrada():
    datos = sys.stdin.read().strip().split()
    if not datos:
        return 0, 0, []
    it = iter(datos)
    n = int(next(it))
    m = int(next(it))
    aristas = []
    for _ in range(m):
        u = int(next(it)); v = int(next(it))
        aristas.append((u, v))
    return n, m, aristas

def construir_adyacencia(no_nodos, aristas):
    """Grafo no dirigido para colorear y orientar luego L->R."""
    ady = [[] for _ in range(no_nodos)]
    for u, v in aristas:
        ady[u].append(v)
        ady[v].append(u)
    return ady

def biparticionar_por_bfs(ady):
    n = len(ady)
    color = [-1] * n
    for inicio in range(n):
        if color[inicio] != -1:
            continue
        if not ady[inicio]:
            # Nodo aislado: lo dejamos sin color (no afecta)
            continue
        color[inicio] = 0
        q = deque([inicio])
        while q:
            u = q.popleft()
            for v in ady[u]:
                if color[v] == -1:
                    color[v] = 1 - color[u]
                    q.append(v)
                elif color[v] == color[u]:
                    raise ValueError("El grafo no es bipartito (conflicto de coloreo).")
    L = {i for i, c in enumerate(color) if c == 0}
    R = {i for i, c in enumerate(color) if c == 1}
    return color, L, R

def orientar_L_a_R(aristas, color):
    """
    Devuelve una lista de adyacencia dirigida de L hacia R acorde al color.
    Solo se agregan aristas u->v si color[u]=0 y color[v]=1.
    """
    n = len(color)
    ady_LR = [[] for _ in range(n)]
    for u, v in aristas:
        if color[u] == 0 and color[v] == 1:
            ady_LR[u].append(v)
        elif color[v] == 0 and color[u] == 1:
            ady_LR[v].append(u)
        else:
            # Si alguno es -1 (aislado) o ambos mismo color, no agrega
            pass
    return ady_LR
INF = 10**18

def bfs_niveles(L, ady_LR, pareja_L, pareja_R, distancia):
    """
    BFS por niveles desde los libres de L.
    Retorna True si existe al menos un camino aumentante.
    """
    cola = deque()
    for u in L:
        if pareja_L[u] == -1:
            distancia[u] = 0
            cola.append(u)
        else:
            distancia[u] = INF

    existe_camino = False
    while cola:
        u = cola.popleft()
        for v in ady_LR[u]:
            w = pareja_R[v]
            if w != -1:
                if distancia[w] == INF:
                    distancia[w] = distancia[u] + 1
                    cola.append(w)
            else:
                # Alcanzamos un libre en R: hay camino aumentante
                existe_camino = True
    return existe_camino

def dfs_aumentar(u, ady_LR, pareja_L, pareja_R, distancia):
    """
    DFS que intenta aumentar el emparejamiento desde u (en L).
    Sigue la estructura de niveles construida por BFS.
    """
    for v in ady_LR[u]:
        w = pareja_R[v]
        if w == -1 or (distancia[w] == distancia[u] + 1 and dfs_aumentar(w, ady_LR, pareja_L, pareja_R, distancia)):
            pareja_L[u] = v
            pareja_R[v] = u
            return True
    distancia[u] = INF
    return False

def hopcroft_karp(L, R, ady_LR, n):
    pareja_L = [-1] * n
    pareja_R = [-1] * n
    distancia = [INF] * n
    emparejados = 0

    while bfs_niveles(L, ady_LR, pareja_L, pareja_R, distancia):
        for u in L:
            if pareja_L[u] == -1:
                if dfs_aumentar(u, ady_LR, pareja_L, pareja_R, distancia):
                    emparejados += 1

    aristas_emparejadas = []
    for u in L:
        v = pareja_L[u]
        if v != -1:
            aristas_emparejadas.append((u, v))
    return emparejados, aristas_emparejadas
def main():
    no_nodos, no_aristas, aristas = leer_entrada()

    # Construir grafo no dirigido para bipartición
    ady = construir_adyacencia(no_nodos, aristas)

    try:
        color, L, R = biparticionar_por_bfs(ady)
    except ValueError as e:
        print("Error:", e)
        return

    # Orientar de L hacia R
    ady_LR = orientar_L_a_R(aristas, color)

    # Ejecutar Hopcroft–Karp
    tam, emp = hopcroft_karp(L, R, ady_LR, no_nodos)

    # Salida pedida
    print("Tamaño del emparejamiento máximo:", tam)
    if emp:
        print("Aristas del emparejamiento (u v):")
        for u, v in sorted(emp):
            print(u, v)

if __name__ == "__main__":
    main()
