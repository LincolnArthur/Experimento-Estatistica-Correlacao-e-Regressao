# Memória de cálculo: Correlação e Regressão

Dados: `dados/dados_regressao.csv` (gerado por `ExperimentoRegressao.java`).  
y = tempo médio por busca (ns) em cada repetição; todas as observações entram no ajuste.


## ArrayLinear

### ArrayLinear: y = tempo por busca (ns), x = n

N = 120 observações

| Somatório | Valor |
|---|---|
| Σx | 35.600.000,0000 |
| Σy | 9.556.574,5010 |
| Σxy | 5.068.742.347.030,0000 |
| Σx² | 21.438.500.000.000,0000 |
| Σy² | 1.320.959.621.279,8572 |

**Inclinação**  
b = (N·Σxy − Σx·Σy) / (N·Σx² − (Σx)²)  
b = (120·5.068.742.347.030,0000 − 35.600.000,0000·9.556.574,5010) / (120·21.438.500.000.000,0000 − (35.600.000,0000)²)  
b = 268.035.029.407.999,9375 / 1,3053e+15 = **0,205350**

**Intercepto**  
a = ȳ − b·x̄ = Σy/N − b·Σx/N  
a = 79.638,1208 − 0,205350·296.666,6667 = **18.717,6462**

**Coeficiente de correlação de Pearson**  
r = (N·Σxy − Σx·Σy) / √[(N·Σx² − (Σx)²)·(N·Σy² − (Σy)²)]  
r = 268.035.029.407.999,9375 / √[1,3053e+15 · 67.187.038.360.419,4375] = **0,905108**

**Coeficiente de determinação**  
R² = r² = **0,819220** (conferência: 1 − SQres/SQtot = 1 − 101.217.233.224,1194/559.891.986.336,8291 = 0,819220)

**Erro-padrão da estimativa**  
s = √[SQres/(N−2)] = √[101.217.233.224,1194/118] = **29.287,7647 ns**

**Teste de significância de r** (H₀: ρ = 0)  
t = r·√(N−2)/√(1−r²) = 0,905108·√118/√(1−0,819220) = **23,12** (gl = 118)

**Equação ajustada:** ŷ = 18.717,6462 + 0,205350·n

### ArrayLinear: y = tempo por busca (ns), x = log₂(n)

N = 120 observações

| Somatório | Valor |
|---|---|
| Σx | 2.062,9939 |
| Σy | 9.556.574,5010 |
| Σxy | 178.100.160,4202 |
| Σx² | 35.914,9384 |
| Σy² | 1.320.959.621.279,8572 |

**Inclinação**  
b = (N·Σxy − Σx·Σy) / (N·Σx² − (Σx)²)  
b = (120·178.100.160,4202 − 2.062,9939·9.556.574,5010) / (120·35.914,9384 − (2.062,9939)²)  
b = 1.656.864.349,9680 / 53.848,7786 = **30.768,838084**

**Intercepto**  
a = ȳ − b·x̄ = Σy/N − b·Σx/N  
a = 79.638,1208 − 30.768,838084·17,1916 = **-449.327,9231**

**Coeficiente de correlação de Pearson**  
r = (N·Σxy − Σx·Σy) / √[(N·Σx² − (Σx)²)·(N·Σy² − (Σy)²)]  
r = 1.656.864.349,9680 / √[53.848,7786 · 67.187.038.360.419,4375] = **0,871076**

**Coeficiente de determinação**  
R² = r² = **0,758774** (conferência: 1 − SQres/SQtot = 1 − 135.060.395.409,8663/559.891.986.336,8291 = 0,758774)

**Erro-padrão da estimativa**  
s = √[SQres/(N−2)] = √[135.060.395.409,8663/118] = **33.831,6364 ns**

**Teste de significância de r** (H₀: ρ = 0)  
t = r·√(N−2)/√(1−r²) = 0,871076·√118/√(1−0,758774) = **19,27** (gl = 118)

**Equação ajustada:** ŷ = -449.327,9231 + 30.768,838084·log₂(n)


## ArrayBinario

### ArrayBinario: y = tempo por busca (ns), x = n

N = 120 observações

| Somatório | Valor |
|---|---|
| Σx | 35.600.000,0000 |
| Σy | 30.019,4890 |
| Σxy | 9.452.762.100,0000 |
| Σx² | 21.438.500.000.000,0000 |
| Σy² | 8.106.486,1500 |

**Inclinação**  
b = (N·Σxy − Σx·Σy) / (N·Σx² − (Σx)²)  
b = (120·9.452.762.100,0000 − 35.600.000,0000·30.019,4890) / (120·21.438.500.000.000,0000 − (35.600.000,0000)²)  
b = 65.637.643.599,9999 / 1,3053e+15 = **5,028703e-05**

**Intercepto**  
a = ȳ − b·x̄ = Σy/N − b·Σx/N  
a = 250,1624 − 5,028703e-05·296.666,6667 = **235,2439**

**Coeficiente de correlação de Pearson**  
r = (N·Σxy − Σx·Σy) / √[(N·Σx² − (Σx)²)·(N·Σy² − (Σy)²)]  
r = 65.637.643.599,9999 / √[1,3053e+15 · 71.608.618,1824] = **0,214695**

**Coeficiente de determinação**  
R² = r² = **0,046094** (conferência: 1 − SQres/SQtot = 1 − 569.232,4691/596.738,4849 = 0,046094)

**Erro-padrão da estimativa**  
s = √[SQres/(N−2)] = √[569.232,4691/118] = **69,4551 ns**

**Teste de significância de r** (H₀: ρ = 0)  
t = r·√(N−2)/√(1−r²) = 0,214695·√118/√(1−0,046094) = **2,39** (gl = 118)

**Equação ajustada:** ŷ = 235,2439 + 5,028703e-05·n

### ArrayBinario: y = tempo por busca (ns), x = log₂(n)

N = 120 observações

| Somatório | Valor |
|---|---|
| Σx | 2.062,9939 |
| Σy | 30.019,4890 |
| Σxy | 521.382,2064 |
| Σx² | 35.914,9384 |
| Σy² | 8.106.486,1500 |

**Inclinação**  
b = (N·Σxy − Σx·Σy) / (N·Σx² − (Σx)²)  
b = (120·521.382,2064 − 2.062,9939·30.019,4890) / (120·35.914,9384 − (2.062,9939)²)  
b = 635.842,0826 / 53.848,7786 = **11,807920**

**Intercepto**  
a = ȳ − b·x̄ = Σy/N − b·Σx/N  
a = 250,1624 − 11,807920·17,1916 = **47,1652**

**Coeficiente de correlação de Pearson**  
r = (N·Σxy − Σx·Σy) / √[(N·Σx² − (Σx)²)·(N·Σy² − (Σy)²)]  
r = 635.842,0826 / √[53.848,7786 · 71.608.618,1824] = **0,323801**

**Coeficiente de determinação**  
R² = r² = **0,104847** (conferência: 1 − SQres/SQtot = 1 − 534.172,0466/596.738,4849 = 0,104847)

**Erro-padrão da estimativa**  
s = √[SQres/(N−2)] = √[534.172,0466/118] = **67,2821 ns**

**Teste de significância de r** (H₀: ρ = 0)  
t = r·√(N−2)/√(1−r²) = 0,323801·√118/√(1−0,104847) = **3,72** (gl = 118)

**Equação ajustada:** ŷ = 47,1652 + 11,807920·log₂(n)
