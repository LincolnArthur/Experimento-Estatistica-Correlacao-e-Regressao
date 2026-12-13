# Experimento-Estatistica-Correlacao-e-Regressao

Análise da relação entre o tamanho de uma estrutura de dados e o tempo de busca, por meio de correlação e regressão linear simples.

Trabalho da disciplina de Estatística e Probabilidade para Computação (Univasf, atividade EPC::T2,
Prof. Brauliro Gonçalves Leal). Continuação do
[Trabalho 1](https://github.com/LincolnArthur/Experimento-Estatistica-Teste-de-Estresse): duas
das estruturas usadas lá (array com busca sequencial e array ordenado com busca binária) são
medidas em 12 tamanhos, de 10 mil a 1 milhão de elementos, com 10 repetições por tamanho. Para cada
estrutura são ajustados dois modelos, tempo em função de n e tempo em função de log₂ n, para
verificar se o tempo cresce como prevê a complexidade teórica: O(n) na busca sequencial e
O(log n) na busca binária.

## Estrutura da pasta

- `src/` — código-fonte.
  - `ExperimentoRegressao.java` — experimento (arquivo único, sem dependências).
  - `analise_regressao.py` — regressão, correlação, memória de cálculo e gráficos.
- `dados/dados_regressao.csv` — dados brutos (240 linhas: 2 estruturas × 12 tamanhos × 10 repetições).
- `resultados/` — saídas da análise:
  - `memoria_de_calculo.md` — somatórios e fórmulas com os números substituídos.
  - `planilha_calculos.xlsx` — os mesmos cálculos em fórmulas de planilha (conferidos com SLOPE e CORREL).
  - `resumo_regressao.csv` — tabela-síntese dos 4 ajustes.
  - `graficos/` — dispersão com reta ajustada e resíduos de cada modelo, e médias por tamanho.
- `docs/` — relatório técnico final (`relatorio_tecnico.docx` e `relatorio_tecnico.pdf`).

## Como rodar

Da raiz do repositório (Java 11+ e Python 3 com matplotlib e openpyxl):

```bash
java src/ExperimentoRegressao.java     # grava dados/dados_regressao.csv (cerca de 1 min)
python3 src/analise_regressao.py       # grava tudo em resultados/
```

No CachyOS/Arch, as bibliotecas do Python vêm do pacman:
`sudo pacman -S python-matplotlib python-openpyxl`.

Também dá pra rodar os dois arquivos direto pelo Code Runner do VS Code: o Java acha a pasta
`dados/` tanto da raiz quanto de dentro de `src/`, e o Python usa caminhos a partir da raiz.

A semente do gerador aleatório é fixa (20262), então os valores inseridos são sempre os mesmos.
Os tempos, por outro lado, dependem da máquina: o relatório registra o hardware usado
(Intel Core i5-8250U, 16 GB de RAM, CachyOS, Java 21). Para medições mais estáveis, rode com o
computador sem outros programas abertos e, se o processador esquentar muito, com a frequência
travada (por exemplo, `sudo cpupower frequency-set -u 1.6GHz`).

## Resultados

| Estrutura | Modelo | r | R² |
|---|---|---|---|
| Busca sequencial | tempo × n | 0,905 | 0,819 |
| Busca sequencial | tempo × log₂ n | 0,871 | 0,759 |
| Busca binária | tempo × n | 0,215 | 0,046 |
| Busca binária | tempo × log₂ n | 0,324 | 0,105 |

Nas duas estruturas, o modelo previsto pela teoria foi o de maior R². Na busca binária a
correlação é significativa mas fraca, porque a variação prevista no intervalo estudado (cerca de
78 ns) é da mesma ordem do ruído de medição, agravado pelo thermal throttling do processador.
A discussão completa está no relatório.
