from collections import deque
import time
import tracemalloc

def encontrar_caminho_dfs(grafo, inicio, fim):
    if inicio == fim:
        return [[inicio]]
    
    pilha_caminhos = [[inicio]]
    visitados = set()

    while pilha_caminhos:
        caminho_atual = pilha_caminhos.pop()
        ultimo_vertice = caminho_atual[-1]

        if ultimo_vertice in visitados:
            continue

        visitados.add(ultimo_vertice)
        for vizinho in grafo.get(ultimo_vertice, []):
            if vizinho not in visitados:
                novo_caminho = list(caminho_atual)
                novo_caminho.append(vizinho)

                if vizinho == fim:
                    return novo_caminho
                
                pilha_caminhos.append(novo_caminho)
    return None


def encontrar_caminho_bfs(grafo, inicio, fim):

    if inicio == fim:
        return [inicio]
    
    visitados = set()
    fila_caminhos = deque([[inicio]])
    visitados.add(inicio)

    while fila_caminhos:
        caminho_atual = fila_caminhos.popleft()
        ultimo_vertice = caminho_atual[-1]

        for vizinho in grafo.get(ultimo_vertice, []):
            if vizinho not in visitados:
                novo_caminho = list(caminho_atual)
                novo_caminho.append(vizinho)

                if vizinho == fim:
                    return novo_caminho
                
                visitados.add(vizinho)
                fila_caminhos.append(novo_caminho)

    return None

grafo = {
1: [2],
2: [3, 4, 19],
3: [5, 6, 7],
4: [8, 9, 10],
5: [3],
6: [3],
7: [3, 11, 12, 13],
8: [4],
9: [14, 15, 16, 17],
10: [4, 18, 19],
11: [7],
12: [7, 20, 21],
13: [7, 22, 23, 24],
14: [9],
15: [9],
16: [9],
17: [9],
18: [10],
19: [2, 10, 25, 27],
20: [12],
21: [12, 26, 27],
22: [13],
23: [13, 28],
24: [13, 29, 28],
25: [19],
26: [21],
27: [19, 21, 30, 31],
28: [23, 24, 32],
29: [24],
30: [27, 33],
31: [27, 30, 34],
32: [28],
33: [30],
34: [31, 35, 36],
35: [34],
36: [34, 37, 40],
37: [36, 38, 39],
38: [37],
39: [37],
40: [36],
}

inicio = 1
fim = 40

tracemalloc.start()

inicio_t = time.perf_counter()
caminho_dfs = encontrar_caminho_dfs(grafo, inicio, fim)
fim_t = time.perf_counter()

_, memoria_pico = tracemalloc.get_traced_memory()
tracemalloc.stop()

print('Caminho DFS:', caminho_dfs)
print(f'Tempo de execução: {fim_t - inicio_t:.10f} segundos')
print(f"Memória DFS: {memoria_pico / 1024} KB")
print()

tracemalloc.start()

inicio_t = time.perf_counter()
caminho_bfs = encontrar_caminho_bfs(grafo, inicio, fim)
fim_t = time.perf_counter()

_, memoria_pico = tracemalloc.get_traced_memory()
tracemalloc.stop()

print('Caminho BFS:', caminho_bfs)
print(f"Tempo de execução BFS: {fim_t - inicio_t:.10f} segundos")
print(f"Memória BFS: {memoria_pico / 1024} KB")
