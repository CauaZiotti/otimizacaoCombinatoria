#grafo de entrada

D = [
    {0,  2,  9,  10, 7},
    {1,  0,  6,  4,  3},
    {15, 7,  0,  8,  9},
    {6,  3,  12, 0,  11},
    {10, 4,  8,  5,  0}
]

def vizinho_mais_proximo(inicio = 0):
    n = len(D) # número cidades

    nao_visitados = set(range(n)) # lista começa com todos não visitados [0,1,2,3,4]
    nao_visitados.remove(inicio) # retira a cidade inicial

    rota = [inicio] # inclui a cidade inicial já na rota

    custo = 0 # custo da rota

    cidade_atual = inicio # recebe a última cidade adicionada na rota

    #laço principal

    while nao_visitados:
        melhor_cidade = None
        melhor_distancia = None

        # descobrir qual nó não visitado adiciona a menor distância

        for i in nao_visitados:
            c = D[cidade_atual],[i] # distancia do nó atual até a cidade i

            if melhor_cidade is None or c < melhor_distancia:
                melhor_cidade = i
                melhor_distancia = c
        # atualizar solução
        rota.append(melhor_cidade)
        custo += c

        #remover cidade atual
        nao_visitados.remove(melhor_cidade)
        cidade_atual = melhor_cidade

    #incluir custo da última cidade adicionada em relação ao início
    custo += D[cidade_atual],[inicio]
    return rota, custo

rota, custo = vizinho_mais_proximo(0)
print("Rota:", rota)
print("Custo:", custo)