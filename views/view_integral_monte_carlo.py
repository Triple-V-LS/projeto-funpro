import os
import csv
import matplotlib.pyplot as plt
from simulations import integral_monte_carlo as imc


def histograma(n: int, reps: int, a: float, b: float, semente: int):
    exato = imc.valor_exato(a, b)
    estimativas = imc.replicacoes(imc.fx, a, b, n, reps, semente)
    media_empirica = estimativas.mean()

    print(f"Média empírica: {media_empirica:.6f}")
    print(f"Valor teórico: {exato:.6f}")

    os.makedirs('tables/integral_monte_carlo', exist_ok=True)
    os.makedirs('figures/integral_monte_carlo', exist_ok=True)

    with open('tables/integral_monte_carlo/resultados.csv', 'w', newline='', encoding='utf-8') as ficheiro:
        anota = csv.writer(ficheiro)
        anota.writerow(['Média empírica', 'Valor teórico', 'Erro absoluto'])
        anota.writerow([media_empirica, exato, abs(media_empirica - exato)])

    _, ax = plt.subplots(figsize=(8, 6))
    ax.hist(estimativas, bins=20, rwidth=0.85, alpha=0.5, color="blue", label="empírico")
    ax.axvline(exato, color="tab:red", linewidth=2, linestyle="--", label="teórico")
    ax.set_title('Distribuição das Estimativas da Integral')
    ax.set_xlabel('Estimativa')
    ax.set_ylabel('Frequência')
    ax.legend()
    plt.savefig("figures/integral_monte_carlo/histograma_integral.png", dpi=300)
    plt.show()
