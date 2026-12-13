<div align="center">

# Correlação e Regressão: Tamanho da Estrutura × Tempo de Busca

**Verificação experimental da complexidade das buscas sequencial e binária por meio de correlação e regressão linear simples**

[![Java](https://img.shields.io/badge/Java-11%2B-ED8B00?logo=openjdk&logoColor=white)](src/ExperimentoRegressao.java)
[![Python](https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white)](src/analise_regressao.py)
[![Relatório](https://img.shields.io/badge/relat%C3%B3rio-PDF-B30B00?logo=adobeacrobatreader&logoColor=white)](docs/relatorio_tecnico.pdf)
[![Release](https://img.shields.io/github/v/release/LincolnArthur/Experimento-Estatistica-Correlacao-e-Regressao?label=release)](https://github.com/LincolnArthur/Experimento-Estatistica-Correlacao-e-Regressao/releases)

Estatística e Probabilidade para Computação · UNIVASF · 2026.2
Prof. Brauliro Gonçalves Leal · Atividade EPC::T2

</div>

---

## Sumário

- [Sobre](#sobre)
- [Pergunta e hipótese](#pergunta-e-hipótese)
- [Resultados](#resultados)
- [Como rodar](#como-rodar)
- [Estrutura do repositório](#estrutura-do-repositório)
- [Metodologia](#metodologia)
- [Ambiente](#ambiente)
- [Trabalho anterior](#trabalho-anterior)

## Sobre

A análise de complexidade diz que a busca sequencial cresce em **O(n)** e a busca binária em **O(log n)**. Esses modelos contam operações, mas o que se mede na prática é tempo de execução, sujeito a cache, sistema operacional, JIT e temperatura do processador.

Este trabalho mede o tempo de busca das duas estruturas em **12 tamanhos** (de 10 mil a 1 milhão de elementos, com 10 repetições cada) e usa **correlação de Pearson** e **regressão linear simples** para verificar se o tempo segue o modelo teórico.

## Pergunta e hipótese

> O tempo médio de uma busca cresce linearmente com **n** na busca sequencial e linearmente com **log₂ n** na busca binária?

Para cada estrutura são ajustados dois modelos, `ŷ = a + b·n` e `ŷ = a + b·log₂ n`. A hipótese é que o modelo previsto pela teoria tenha o maior R².

## Resultados

| Estrutura | Modelo | r | R² | t | Teoria confirmada? |
|---|---|:-:|:-:|:-:|:-:|
| Busca sequencial | tempo × n | **0,905** | **0,819** | 23,12 | ✅ |
| Busca sequencial | tempo × log₂ n | 0,871 | 0,759 | 19,27 | |
| Busca binária | tempo × n | 0,215 | 0,046 | 2,39 | |
| Busca binária | tempo × log₂ n | **0,324** | **0,105** | 3,72 | ✅ (correlação fraca) |

*N = 120 observações por ajuste; valor crítico t(0,025; 118) ≈ 1,98.*

<p align="center">
  <img src="resultados/graficos/ArrayLinear_x_n.png" width="85%" alt="Busca sequencial: tempo por busca em função de n, com reta ajustada e resíduos">
</p>

**Busca sequencial.** A correlação com n é forte e significativa. A inclinação indica um custo de cerca de **0,21 ns por elemento** armazenado, ou cerca de 0,41 ns por comparação, já que a busca percorre em média metade do vetor.

<p align="center">
  <img src="resultados/graficos/ArrayBinario_x_log2n.png" width="85%" alt="Busca binária: tempo por busca em função de log2 n, com reta ajustada e resíduos">
</p>

**Busca binária.** O modelo em log₂ n superou o modelo em n e é significativo, mas fraco. No intervalo estudado, a teoria prevê uma variação de apenas ~78 ns, da mesma ordem do ruído de medição (erro-padrão de 67 ns), agravado pelo *thermal throttling* do processador. No ajuste sobre as médias por tamanho, só o modelo logarítmico é significativo (R² = 0,469).

A discussão completa, com memória de cálculo e dados brutos, está no [relatório técnico](docs/relatorio_tecnico.pdf).

## Como rodar

Requisitos: **Java 11+** e **Python 3** com `matplotlib` e `openpyxl`.

```bash
git clone https://github.com/LincolnArthur/Experimento-Estatistica-Correlacao-e-Regressao.git
cd Experimento-Estatistica-Correlacao-e-Regressao

java src/ExperimentoRegressao.java     # coleta: grava dados/dados_regressao.csv (~1 min)
python3 src/analise_regressao.py       # análise: grava tudo em resultados/
```

> [!NOTE]
> No CachyOS/Arch, as bibliotecas vêm do pacman: `sudo pacman -S python-matplotlib python-openpyxl`.
> Os dois arquivos também rodam direto pelo Code Runner do VS Code.

> [!TIP]
> Para medições mais estáveis, feche outros programas e, se o processador esquentar, trave a frequência durante a coleta:
> `sudo cpupower frequency-set -u 1.6GHz` (depois volte com `-u 3.4GHz`).

> [!IMPORTANT]
> A semente é fixa (`20262`), então os **valores inseridos** são sempre os mesmos. Os **tempos** dependem da máquina, e rodar o Java de novo sobrescreve `dados/dados_regressao.csv`. Os dados versionados aqui são os usados no relatório.

## Estrutura do repositório

```
.
├── src/
│   ├── ExperimentoRegressao.java   # experimento (arquivo único, sem dependências)
│   └── analise_regressao.py        # regressão, correlação, memória de cálculo e gráficos
├── dados/
│   └── dados_regressao.csv         # dados brutos: 2 estruturas × 12 tamanhos × 10 repetições
├── resultados/
│   ├── memoria_de_calculo.md       # somatórios e fórmulas com os números substituídos
│   ├── planilha_calculos.xlsx      # mesmos cálculos em fórmulas (conferidos com SLOPE e CORREL)
│   ├── resumo_regressao.csv        # síntese dos 4 ajustes
│   └── graficos/                   # dispersão + reta ajustada + resíduos
└── docs/
    ├── relatorio_tecnico.pdf       # relatório entregue
    └── relatorio_tecnico.docx
```

## Metodologia

| Item | Valor |
|---|---|
| Estruturas | `ArrayLinear` (busca sequencial) e `ArrayBinario` (vetor ordenado + busca binária) |
| Tamanhos (n) | 10k, 25k, 50k, 75k, 100k, 150k, 200k, 300k, 400k, 500k, 750k, 1M |
| Repetições | 10 por tamanho (estrutura recriada do zero a cada uma) |
| Buscas medidas | 1.000 (sequencial) e 100.000 (binária) por repetição |
| Variável resposta | tempo médio por busca (ns), via `System.nanoTime()` |
| Aquecimento | 15 rodadas globais + 2.000 buscas por repetição, descartadas |
| Modelos | `ŷ = a + b·x`, com x = n e x = log₂ n (mínimos quadrados) |
| Estatísticas | r de Pearson, R², erro-padrão da estimativa e teste t (H₀: ρ = 0) |

As fórmulas usadas:

```
b  = (N·Σxy − Σx·Σy) / (N·Σx² − (Σx)²)
a  = ȳ − b·x̄
r  = (N·Σxy − Σx·Σy) / √[(N·Σx² − (Σx)²)·(N·Σy² − (Σy)²)]
R² = r²
t  = r·√(N − 2) / √(1 − r²)
```

## Ambiente

| | |
|---|---|
| Processador | Intel Core i5-8250U (1,6 GHz, até 3,4 GHz em turbo) |
| Memória | 16 GB |
| Sistema | CachyOS Linux |
| Java | OpenJDK 21.0.13.1 |

## Trabalho anterior

Este é o segundo trabalho da disciplina. O primeiro, um teste de estresse com cinco estruturas de dados analisado com estatística descritiva, está em
[**Experimento-Estatistica-Teste-de-Estresse**](https://github.com/LincolnArthur/Experimento-Estatistica-Teste-de-Estresse).
