# :chart_with_upwards_trend: Experimentos Aleatórios: Programa em Terminal Interativo
Este projeto consiste em uma aplicação interativa desenvolvida em Python para a simulação e análise de fenômenos probabilísticos. Por meio de um menu tutorial baseado em texto, o sistema permite que o usuário escolha um entre 4 experimentos ([Experimentos](#experimentos)), configure seus parâmetros dinamicamente e execute replicações com o objetivo de confrontar as estimativas empíricas obtidas *in silico* com os valores analíticos previstos pela teoria da probabilidade. Além do feedback numérico no terminal, a aplicação exporta automaticamente gráficos e tabelas comparativas (`.png` e `.csv`) para o armazenamento local.

<div align="center">

[![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)](https://www.python.org/)
[![Jupyter Notebook](https://img.shields.io/badge/jupyter-%23FA0F00.svg?style=for-the-badge&logo=jupyter&logoColor=white)](https://jupyter.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg?style=for-the-badge)](LICENSE)

</div>

---

## Sumário
- [Experimentos](#experimentos)
- [Tecnologias](#principais-tecnologias)
- [Como Executar](#como-executar)
- [Licença](#licença)

---

## Experimentos

A aplicação reúne quatro experimentos probabilísticos independentes, cada um encapsulado em seus próprios módulos de simulação e de visualização:

### 1. Passeio Aleatório Unidimensional Simétrico (PADS)
Analisa o comportamento de uma partícula que parte da origem ($S_0 = 0$) e realiza $N$ passos discretos e equiprováveis ($+1$ ou $-1$). O experimento investiga a probabilidade de retorno exato à origem ao final da caminhada ($S_N = 0$), avaliando:
* **Convergência de Monte Carlo:** Fixando o número de passos $N$ e variando o volume de replicações $M$ para ilustrar a Lei dos Grandes Números frente à solução combinatória exata.
* **Limite Nulo (Aproximação de Stirling):** Fixando $M$ e aumentando $N$ para demonstrar a convergência assintótica da probabilidade de retorno para zero.

### 2. Teorema do Limite Central
Demonstra empiricamente que a distribuição das médias de amostras aleatórias independentes e identicamente distribuídas (i.i.d.) converge para uma distribuição normal à medida que o tamanho da amostra cresce, independentemente da distribuição original dos dados (como Uniforme, Exponencial ou Bernoulli). O experimento permite configurar a distribuição base, o tamanho de cada amostra ($n$) e o número de replicações ($M$), confrontando o histograma das médias amostrais simuladas com a curva de densidade normal teórica ($\mathcal{N}(\mu, \sigma^2/n)$).

### 3. Ruína do Apostador
Modela a evolução do capital de um jogador ao longo de rodadas sucessivas e independentes até atingir uma meta financeira estabelecida ou ir à falência. A simulação recebe como parâmetros o capital inicial, a meta desejada, a probabilidade de vitória em cada rodada ($p$), o número de replicações e a semente (*seed*) de aleatoriedade, comparando a taxa empírica de sucesso com a probabilidade teórica de ruína/vitória.

### 4. Integração de Monte Carlo
Estima numericamente o valor de integrais definidas ($I = \int_{a}^{b} f(x)\,dx$) por meio da geração de amostras aleatórias uniformemente distribuídas no intervalo de integração ($X_i \sim U(a, b)$). Aplicado à função polinomial $f(x) = x^2 + x^3 + 4x$, o experimento permite configurar os limites de integração $[a, b]$, o tamanho da amostra ($n$) e o número de replicações, ilustrando a convergência do estimador empírico pela Lei Forte dos Grandes Números e a normalidade assintótica das estimativas (TCL) em comparação com o valor analítico exato obtido pelo Teorema Fundamental do Cálculo.

---

## Principais Tecnologias
- Git / GitHub
- Python / Jupyter Notebook
- Visual Studio Code

---

## Como Executar

### Pré-requisitos
Certifique-se de ter o **Python 3.10+** instalado em sua máquina, juntamente com um ambiente compatível com Jupyter Notebooks (como **VS Code**, **JupyterLab** ou **Google Colab**).

### Passo a Passo

1. **Clone o repositório e acesse a pasta do projeto:**
   ```bash
   git clone https://github.com/Triple-V-LS/projeto-funpro.git
   cd projeto-funpro

2. **Instale as dependências necessárias:**
    ```bash
    pip install -r requirements.txt

3. **Inicie o notebook principal:**
Abra o arquivo ``main.ipynb`` no seu editor de preferência e execute todas as células.

4. **Interaja com o menu:**
- Escolha o número correspondente ao experimento desejado no menu.
- Informe os parâmetros solicitados.
- Verifique os resultados no display e nas pastas ```/figures``` e ```/tables```.

## Licença
[MIT License](./LICENSE)