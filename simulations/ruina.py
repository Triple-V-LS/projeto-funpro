import os
import random

def jogar(capital, meta, p):
    caminho = [capital]
    while capital > 0 and capital < meta:
        if random.random() < p:
            capital = capital + 1
        else:
            capital = capital - 1
        caminho.append(capital)
    quebrou = (capital == 0)
    return quebrou, caminho

def prob_teorica(i, meta, p):
    if p == 0.5:
        return 1 - i / meta
    q = 1 - p
    r = q / p
    return (r ** i - r ** meta) / (1 - r ** meta)

def estimar(capital, meta, p, n_jogos):
    quebras = 0
    for k in range(n_jogos):
        quebrou, caminho = jogar(capital, meta, p)
        if quebrou:
            quebras = quebras + 1
    return quebras / n_jogos

#############################################################################

def get_results(meta, p, n_jogos, semente) -> dict:
    random.seed(semente)
        
    if not os.path.exists("saida"):
        os.mkdir("saida")

    print("\nIniciando simulacao...")

    # de quantos em quantos capitais vamos avisar o progresso
    passo = max(1, (meta - 1) // 10)

    # estimando para todos os capitais iniciais possiveis
    capitais = []
    empiricos = []
    teoricos = []
    for c in range(1, meta):
        capitais.append(c)
        empiricos.append(estimar(c, meta, p, n_jogos))
        teoricos.append(prob_teorica(c, meta, p))
        if c % passo == 0 or c == meta - 1:
            porcentagem = int(c / (meta - 1) * 100)
            print("Simulando... capital", c, "de", meta - 1, "(" + str(porcentagem) + "%)")
    print("\nSimulação finalizada!")
    return {
        'capitais': capitais,
        'empiricos': empiricos,
        'teoricos': teoricos
    }