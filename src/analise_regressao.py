# Análise do Trabalho 2 (Correlação e Regressão).
#
# Lê os dados gerados pelo ExperimentoRegressao.java e, pra cada estrutura,
# ajusta dois modelos lineares y = a + b*x:
#   modelo 1: x = n
#   modelo 2: x = log2(n)
# onde y = tempo médio por busca (ns). Todas as observações entram no ajuste
# (n x repetições), não só as médias de cada tamanho.
#
# Pra rodar, de qualquer pasta:
#   python3 src/analise_regressao.py
#
# Lê:    dados/dados_regressao.csv
# Gera, em resultados/:
#   memoria_de_calculo.md    somatórios e fórmulas com os números substituídos
#   resumo_regressao.csv     tabela-síntese dos 4 ajustes
#   planilha_calculos.xlsx   dados brutos + colunas x, y, xy, x², y² com fórmulas do Excel
#   graficos/*.png           dispersão com a reta ajustada e gráfico de resíduos
import csv
import math
import os

try:
    import matplotlib
except ImportError:
    raise SystemExit("matplotlib nao instalado. No terminal, rode:\n"
                     "    sudo pacman -S python-matplotlib python-openpyxl\n"
                     "(CachyOS/Arch)")
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# caminhos relativos à raiz do repositório (a pasta acima de src/)
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ARQ = os.path.join(RAIZ, "dados", "dados_regressao.csv")
PASTA_RES = os.path.join(RAIZ, "resultados")
PASTA_GRAF = os.path.join(PASTA_RES, "graficos")

# azul/laranja: combinação que continua dando pra distinguir com daltonismo
AZUL, LARANJA, CINZA = "#1f5fbf", "#e07b00", "#666666"

# (coluna do CSV usada como x, rótulo curto, rótulo do eixo)
MODELOS = [("n", "n", "n (elementos)"),
           ("log2n", "log₂(n)", "log₂(n)")]


def ler_dados():
    # lê o CSV e agrupa as observações por estrutura
    dados = {}
    with open(ARQ, newline="", encoding="utf-8") as f:
        for lin in csv.DictReader(f):
            dados.setdefault(lin["estrutura"], []).append({
                "n": float(lin["n"]),
                "log2n": float(lin["log2n"]),
                "rep": int(lin["repeticao"]),
                "y": float(lin["tempoPorBuscaNs"]),
            })
    return dados


def regressao(xs, ys):
    # regressão linear simples por mínimos quadrados, calculada direto pelos
    # somatórios (as mesmas fórmulas que aparecem na memória de cálculo)
    N = len(xs)
    Sx, Sy = sum(xs), sum(ys)
    Sxy = sum(x * y for x, y in zip(xs, ys))
    Sx2 = sum(x * x for x in xs)
    Sy2 = sum(y * y for y in ys)
    num = N * Sxy - Sx * Sy
    den_x = N * Sx2 - Sx ** 2
    den_y = N * Sy2 - Sy ** 2
    b = num / den_x
    a = Sy / N - b * Sx / N
    r = num / math.sqrt(den_x * den_y)
    R2 = r * r
    res = [y - (a + b * x) for x, y in zip(xs, ys)]
    SQres = sum(e * e for e in res)
    SQtot = sum((y - Sy / N) ** 2 for y in ys)
    s = math.sqrt(SQres / (N - 2))  # erro-padrão da estimativa
    t = r * math.sqrt(N - 2) / math.sqrt(1 - R2)  # teste t de H0: rho = 0 (correlação nula)
    return dict(N=N, Sx=Sx, Sy=Sy, Sxy=Sxy, Sx2=Sx2, Sy2=Sy2, num=num,
                den_x=den_x, den_y=den_y, a=a, b=b, r=r, R2=R2,
                SQres=SQres, SQtot=SQtot, s=s, t=t, res=res)


def fmt(v, casas=4):
    # número no padrão brasileiro (vírgula decimal, ponto de milhar)
    if abs(v) >= 1e15 or (abs(v) < 1e-3 and v != 0):
        txt = f"{v:.{casas}e}"
    else:
        txt = f"{v:,.{casas}f}"
    return txt.replace(",", "§").replace(".", ",").replace("§", ".")


def memoria(est, rot, R):
    # monta o trecho da memória de cálculo (em markdown) de um ajuste
    m = []
    m.append(f"### {est}: y = tempo por busca (ns), x = {rot}\n")
    m.append(f"N = {R['N']} observações\n")
    m.append("| Somatório | Valor |\n|---|---|")
    for k, nome in [("Sx", "Σx"), ("Sy", "Σy"), ("Sxy", "Σxy"), ("Sx2", "Σx²"), ("Sy2", "Σy²")]:
        m.append(f"| {nome} | {fmt(R[k])} |")
    m.append("")
    m.append("**Inclinação**  \n"
             "b = (N·Σxy − Σx·Σy) / (N·Σx² − (Σx)²)  \n"
             f"b = ({R['N']}·{fmt(R['Sxy'])} − {fmt(R['Sx'])}·{fmt(R['Sy'])}) / "
             f"({R['N']}·{fmt(R['Sx2'])} − ({fmt(R['Sx'])})²)  \n"
             f"b = {fmt(R['num'])} / {fmt(R['den_x'])} = **{fmt(R['b'], 6)}**\n")
    m.append("**Intercepto**  \n"
             "a = ȳ − b·x̄ = Σy/N − b·Σx/N  \n"
             f"a = {fmt(R['Sy'] / R['N'])} − {fmt(R['b'], 6)}·{fmt(R['Sx'] / R['N'])} = **{fmt(R['a'])}**\n")
    m.append("**Coeficiente de correlação de Pearson**  \n"
             "r = (N·Σxy − Σx·Σy) / √[(N·Σx² − (Σx)²)·(N·Σy² − (Σy)²)]  \n"
             f"r = {fmt(R['num'])} / √[{fmt(R['den_x'])} · {fmt(R['den_y'])}] = **{fmt(R['r'], 6)}**\n")
    m.append(f"**Coeficiente de determinação**  \nR² = r² = **{fmt(R['R2'], 6)}** "
             f"(conferência: 1 − SQres/SQtot = 1 − {fmt(R['SQres'])}/{fmt(R['SQtot'])} = "
             f"{fmt(1 - R['SQres'] / R['SQtot'], 6)})\n")
    m.append(f"**Erro-padrão da estimativa**  \ns = √[SQres/(N−2)] = √[{fmt(R['SQres'])}/{R['N'] - 2}] = "
             f"**{fmt(R['s'])} ns**\n")
    m.append(f"**Teste de significância de r** (H₀: ρ = 0)  \nt = r·√(N−2)/√(1−r²) = "
             f"{fmt(R['r'], 6)}·√{R['N'] - 2}/√(1−{fmt(R['R2'], 6)}) = **{fmt(R['t'], 2)}** "
             f"(gl = {R['N'] - 2})\n")
    m.append(f"**Equação ajustada:** ŷ = {fmt(R['a'])} + {fmt(R['b'], 6)}·{rot}\n")
    return "\n".join(m)


def grafico(est, chave, rot, rot_eixo, pts, R):
    # dispersão com a reta ajustada (esquerda) e resíduos (direita)
    xs = [p[chave] for p in pts]
    ys = [p["y"] for p in pts]
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4.6))

    ax1.scatter(xs, ys, s=16, color=AZUL, alpha=0.6, label="observações")
    x0, x1 = min(xs), max(xs)
    ax1.plot([x0, x1], [R["a"] + R["b"] * x0, R["a"] + R["b"] * x1], color=LARANJA, lw=2,
             label=f"ŷ = {fmt(R['a'], 2)} + {fmt(R['b'], 5)}·{rot}\nR² = {fmt(R['R2'], 4)}")
    ax1.set_xlabel(rot_eixo)
    ax1.set_ylabel("tempo por busca (ns)")
    ax1.set_title(f"{est}: tempo × {rot}")
    ax1.legend(loc="upper left", fontsize=9)
    ax1.grid(alpha=0.3)

    # resíduos espalhados ao acaso em volta do zero = modelo adequado;
    # resíduos formando curva (tipo um U) = a relação não é linear nesse x
    ax2.scatter(xs, R["res"], s=16, color=AZUL, alpha=0.6)
    ax2.axhline(0, color=CINZA, lw=1)
    ax2.set_xlabel(rot_eixo)
    ax2.set_ylabel("resíduo (ns)")
    ax2.set_title(f"{est}: resíduos do modelo em {rot}")
    ax2.grid(alpha=0.3)

    fig.tight_layout()
    caminho = os.path.join(PASTA_GRAF, f"{est}_x_{chave}.png")
    fig.savefig(caminho, dpi=150)
    plt.close(fig)
    return caminho


def grafico_medias(dados):
    # tempo médio por tamanho, um gráfico por estrutura (visão geral)
    fig, axs = plt.subplots(1, 2, figsize=(12, 4.6))
    for ax, (est, pts) in zip(axs, dados.items()):
        ns = sorted({p["n"] for p in pts})
        medias = [sum(p["y"] for p in pts if p["n"] == n) / sum(1 for p in pts if p["n"] == n) for n in ns]
        ax.plot(ns, medias, "o-", color=AZUL)
        ax.set_title(f"{est}: tempo médio por busca")
        ax.set_xlabel("n (elementos)")
        ax.set_ylabel("tempo médio por busca (ns)")
        ax.grid(alpha=0.3)
    fig.tight_layout()
    fig.savefig(os.path.join(PASTA_GRAF, "medias_por_tamanho.png"), dpi=150)
    plt.close(fig)


def planilha(dados):
    # planilha com os dados brutos e as contas em fórmulas do Excel, pra dar
    # pra auditar o cálculo célula por célula. SLOPE e CORREL conferem b e r.
    try:
        from openpyxl import Workbook
        from openpyxl.styles import Font
    except ImportError:
        print("openpyxl nao instalado: planilha_calculos.xlsx nao foi gerada.")
        return
    wb = Workbook()
    wb.remove(wb.active)
    for est, pts in dados.items():
        for chave, rot, _ in MODELOS:
            ws = wb.create_sheet(f"{est.replace('Array', '')}_{chave}")
            ws.append(["n", "repetição", f"x = {rot}", "y = tempo/busca (ns)", "x·y", "x²", "y²"])
            for c in ws[1]:
                c.font = Font(bold=True)
            for i, p in enumerate(pts, start=2):
                ws.append([p["n"], p["rep"], p[chave], p["y"],
                           f"=C{i}*D{i}", f"=C{i}^2", f"=D{i}^2"])
            u = len(pts) + 1  # última linha com dados
            # coluna I = nome, coluna J = fórmula
            res = [("N", f"=COUNT(C2:C{u})"), ("Σx", f"=SUM(C2:C{u})"), ("Σy", f"=SUM(D2:D{u})"),
                   ("Σxy", f"=SUM(E2:E{u})"), ("Σx²", f"=SUM(F2:F{u})"), ("Σy²", f"=SUM(G2:G{u})"),
                   ("b", "=(J2*J5-J3*J4)/(J2*J6-J3^2)"), ("a", "=J4/J2-J8*J3/J2"),
                   ("r", "=(J2*J5-J3*J4)/SQRT((J2*J6-J3^2)*(J2*J7-J4^2))"), ("R²", "=J10^2"),
                   ("b (conferência)", f"=SLOPE(D2:D{u},C2:C{u})"),
                   ("r (conferência)", f"=CORREL(C2:C{u},D2:D{u})")]
            for k, (nome, form) in enumerate(res, start=2):
                ws.cell(row=k, column=9, value=nome).font = Font(bold=True)
                ws.cell(row=k, column=10, value=form)
            for col, larg in zip("ABCDEFGHIJ", [10, 10, 14, 20, 16, 18, 16, 3, 16, 18]):
                ws.column_dimensions[col].width = larg
    wb.save(os.path.join(PASTA_RES, "planilha_calculos.xlsx"))


def main():
    # os caminhos são absolutos (a partir de RAIZ), então funciona rodando de
    # qualquer pasta, inclusive pelo Code Runner do VS Code
    if not os.path.exists(ARQ):
        print(f"Arquivo {ARQ} nao encontrado. Rode primeiro o ExperimentoRegressao.java.")
        return

    os.makedirs(PASTA_GRAF, exist_ok=True)
    dados = ler_dados()

    partes = ["# Memória de cálculo: Correlação e Regressão\n",
              "Dados: `dados/dados_regressao.csv` (gerado por `ExperimentoRegressao.java`).  ",
              "y = tempo médio por busca (ns) em cada repetição; todas as observações entram no ajuste.\n"]
    resumo = []
    for est, pts in dados.items():
        partes.append(f"\n## {est}\n")
        for chave, rot, rot_eixo in MODELOS:
            xs = [p[chave] for p in pts]
            ys = [p["y"] for p in pts]
            R = regressao(xs, ys)
            partes.append(memoria(est, rot, R))
            grafico(est, chave, rot, rot_eixo, pts, R)
            resumo.append([est, rot, R["N"], R["a"], R["b"], R["r"], R["R2"], R["s"], R["t"]])
    grafico_medias(dados)

    with open(os.path.join(PASTA_RES, "memoria_de_calculo.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(partes))
    with open(os.path.join(PASTA_RES, "resumo_regressao.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["estrutura", "x", "N", "a", "b", "r", "R2", "erro_padrao_ns", "t"])
        w.writerows(resumo)
    planilha(dados)

    print(f"{'Estrutura':<14}{'x':<9}{'r':>10}{'R²':>10}{'b':>16}{'a':>14}")
    for est, rot, N, a, b, r, R2, s, t in resumo:
        print(f"{est:<14}{rot:<9}{r:>10.4f}{R2:>10.4f}{b:>16.6g}{a:>14.4g}")
    print("\nArquivos gerados em resultados/: memoria_de_calculo.md, resumo_regressao.csv, "
          "planilha_calculos.xlsx, graficos/")


if __name__ == "__main__":
    main()
