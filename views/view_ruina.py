import matplotlib
#matplotlib.use("Agg")
import matplotlib.pyplot as plt
from simulations import ruina

def exportar_csv(capitais: list, empiricos: list, teoricos: list):
    print("Salvando tabela em csv...\n")
    arq = open("tables/ruina-jogador/ruina_tabela.csv", "w")
    arq.write("capital_inicial,empirico,teorico\n")
    for k in range(len(capitais)):
        arq.write(str(capitais[k]) + "," + str(empiricos[k]) + "," + str(teoricos[k]) + "\n")
    arq.close()

def show_figures(meta, capital, p, n_jogos, semente):
    results = ruina.get_results(meta, p, n_jogos, semente)
    capitais = results['capitais']
    empiricos = results['empiricos']
    teoricos = results['teoricos']
    exportar_csv(capitais, empiricos, teoricos)

    # grafico 1: empirico x teorico
    print("Gerando gráfico empírico x teórico...")
    plt.figure()
    plt.plot(capitais, teoricos, label="Teorico")
    plt.plot(capitais, empiricos, "o", label="Empirico")
    plt.xlabel("Capital inicial")
    plt.ylabel("Probabilidade de ruina")
    plt.title("Ruina do jogador")
    plt.legend()
    plt.tight_layout()
    plt.savefig("figures/ruina-jogador/ruina_grafico.png")
    plt.show()
    plt.close()

    # grafico 2: algumas trajetorias
    print("Gerando gráfico das trajetórias...")
    plt.figure()
    for k in range(5):
        quebrou, caminho = ruina.jogar(capital, meta, p)
        plt.plot(caminho)
    plt.xlabel("Rodada")
    plt.ylabel("Capital")
    plt.title("Exemplos de trajetorias")
    plt.tight_layout()
    plt.savefig("figures/ruina-jogador/ruina_trajetorias.png")
    plt.show()
    plt.close()

    print("\nCapital inicial:", capital)
    print("Prob. de ruína (simulada):", empiricos[capital - 1])
    print("Prob. de ruína (teorica):", round(teoricos[capital - 1], 4))