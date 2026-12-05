# 📐 PROVÃO 02 — MATEMÁTICA (PESO 2,5 | 15 Pontos | 24 Questões Reais)

> **ESPECÍFICA DE COMPUTAÇÃO (TSC):** Cada acerto vale **2,5 pontos**! **Não pode zerar!**
> **Como fazer:** Leia a **Aula Dinâmica** de cada tema, resolva as questões reais sem espiar e abra o gabarito comentado logo abaixo.

---

# 🧩 TEMA 1: ARITMÉTICA, PORCENTAGEM, MÉDIA E ÁLGEBRA RÁPIDA (5 questões)

## 🎓 Aula Dinâmica do Tema

### 1. Porcentagem Sucessiva (O Truque dos R\$ 100)
Nunca some nem subtraia porcentagens sucessivas! Quando você gasta 20% e depois 20% **do que restou**, o segundo desconto incide sobre um valor menor.
- **Regra rápida:**
  - Gastou/descontou $p\%$ → **multiplique pelo que sobra:** $(1 - \frac{p}{100})$.
  - Aumentou $p\%$ → **multiplique por:** $(1 + \frac{p}{100})$.
- **Atalho anti-erro:** finja que o valor inicial é **100**! Fica impossível errar!
  - Exemplo: gastou 10% de 100 → sobra 90. Gastou 10% de 90 (= 9) → sobra **81** (81%!).

### 2. Média Aritmética (A Ponte da Soma)
$$\text{Média} = \frac{\text{Soma}}{\text{Quantidade}} \quad \Longleftrightarrow \quad \mathbf{\text{Soma} = \text{Média} \times \text{Quantidade}}$$
Sempre que a questão disser *"a média de $n$ números é $M$"*, troque imediatamente por: **a soma deles é $n \cdot M$**! Quando entra um número novo $x$, a nova soma é $n \cdot M + x$ e a nova quantidade é $n + 1$.

### 3. Potências de 10 (Colocar o Menor em Evidência!)
Para somar ou subtrair potências como $10^{-4} - 10^{-9}$, **NÃO** pode subtrair os expoentes!
- **Macete:** coloque a **menor potência** (ou uma potência comum) em evidência!
  - $10^{-4} - 10^{-9} = 10^{-9}(10^{5} - 1)$
  - Lembre: $\dfrac{10^a}{10^b} = 10^{a - b}$ e $a - b = -(b - a)$ (inverter a subtração troca o sinal!).

### 4. Sistemas do 1º Grau e Truques Algébricos
- **Sistemas com diferenças ("fulano é 0,02 maior que beltrano"):** escreva **todo mundo em função da pessoa que a pergunta quer descobrir**! Assim você resolve com 1 equação só!
- **Equação de Soma e Produto:** se $u + v = S$ e $u \cdot v = P$, então $u$ e $v$ são as raízes de $t^2 - St + P = 0$. (Ex.: soma 5 e produto 6 → números são **2 e 3**!).

---

## 📝 Questões Reais do Tema 1

### Q01 (CEDERJ 2026.1 — Q32) — Porcentagem sucessiva
Da quantia em dinheiro que Lúcia possuía, ela gastou 20% no supermercado e, do que lhe restou após essa compra, gastou 20% na farmácia. Após essas duas despesas, sobrou para Lúcia, em relação ao que possuía inicialmente:
- **(A)** 56%
- **(B)** 60%
- **(C)** 64%
- **(D)** 66%

<details>
<summary>✅ Ver Gabarito Comentado</summary>

**Passo a passo (truque dos R\$ 100):**
1. Começa com **100**.
2. Gastou 20% no mercado (= 20) → sobrou **80**.
3. Gastou 20% de 80 na farmácia ($0,20 \times 80 = 16$) → sobrou $80 - 16 = \mathbf{64}$.
*(Ou direto: $0,8 \times 0,8 = 0,64 = 64\%$.)*

- 🔵 **(C) 64% — CORRETA.**
- 🔴 **(A) 56% — ERRADA:** erro de conta.
- 🔴 **(B) 60% — ERRADA:** pegadinha clássica de somar $20\% + 20\% = 40\%$ e fazer $100\% - 40\% = 60\%$.
- 🔴 **(D) 66% — ERRADA:** erro no cálculo de 20% de 80.
</details>

---

### Q02 (CEDERJ 2026.2 — Q31) — Média aritmética
A média aritmética de $n$ números reais é 35. Acrescentando-se o número 48 a esse conjunto de números, a média aritmética dos $(n+1)$ números assim obtidos é aumentada de uma unidade.
Nas condições acima, o número $n$ é igual a:
- **(A)** 11
- **(B)** 12
- **(C)** 13
- **(D)** 14

<details>
<summary>✅ Ver Gabarito Comentado</summary>

**Passo a passo:**
1. Soma inicial dos $n$ números = $35n$.
2. Entrou o 48 → nova soma = $35n + 48$. Nova média = $35 + 1 = 36$, para $(n+1)$ números.
3. Equação: $35n + 48 = 36(n + 1) \Rightarrow 35n + 48 = 36n + 36 \Rightarrow n = 48 - 36 = \mathbf{12}$.

*(Atalho mental: o 48 passou 12 acima da nova média 36; esses 12 pontos extras deram +1 para cada um dos $n$ números antigos → $n = 12$!)*

- 🔵 **(B) 12 — CORRETA.**
- 🔴 **(A), (C), (D) — ERRADAS:** não fecham a igualdade $35n + 48 = 36(n+1)$.
</details>

---

### Q03 (CEDERJ 2025.2 — Q31) — Sistema do 1º grau
Sabe-se que as alturas, em metros, dos irmãos João, José e Joaquim possuem as seguintes relações:
- I. Joaquim é mais alto que João e João é mais alto que José.
- II. A diferença entre a altura de Joaquim e a altura de João é de 0,02 m.
- III. A diferença entre a altura de João e a altura de José é de 0,01 m.
- IV. A soma das alturas dos três irmãos é 5,41 m.

Com esses dados, conclui-se que a altura de João é de:
- **(A)** 1,79 m
- **(B)** 1,80 m
- **(C)** 1,81 m
- **(D)** 1,82 m

<details>
<summary>✅ Ver Gabarito Comentado</summary>

**Passo a passo (escreva tudo em função de João = $J$):**
1. Joaquim = $J + 0,02$
2. José = $J - 0,01$
3. Soma: $(J + 0,02) + J + (J - 0,01) = 5,41 \Rightarrow 3J + 0,01 = 5,41 \Rightarrow 3J = 5,40 \Rightarrow J = \mathbf{1,80\text{ m}}$.

- 🔵 **(B) 1,80 m — CORRETA.**
- 🔴 **(A) 1,79 m — ERRADA:** é a altura de José!
- 🔴 **(C) 1,81 m — ERRADA:** erro de sinal na soma.
- 🔴 **(D) 1,82 m — ERRADA:** é a altura de Joaquim!
</details>

---

### Q04 (CEDERJ 2026.1 — Q31) — Potências de 10
O valor da expressão $\dfrac{(10)^{-4} - (10)^{-9}}{(10)^{-13} - (10)^{-8}}$ é equivalente a:
- **(A)** $-10.000$
- **(B)** $10.000$
- **(C)** $-100.000$
- **(D)** $100.000$

<details>
<summary>✅ Ver Gabarito Comentado</summary>

**Passo a passo:**
1. Numerador (coloca $10^{-9}$ em evidência): $10^{-9}(10^5 - 1)$.
2. Denominador (coloca $10^{-13}$ em evidência): $10^{-13}(1 - 10^5) = -10^{-13}(10^5 - 1)$.
3. Corta $(10^5 - 1)$ em cima e embaixo! Sobra: $\dfrac{10^{-9}}{-10^{-13}} = -10^{-9 - (-13)} = -10^{4} = \mathbf{-10.000}$.

- 🔵 **(A) $-10.000$ — CORRETA.**
- 🔴 **(B) $10.000$ — ERRADA:** esqueceu que $(10^5 - 1)$ e $(1 - 10^5)$ têm sinais opostos (em cima é positivo, embaixo é negativo!).
- 🔴 **(C) e (D) — ERRADAS:** erro na subtração dos expoentes ($-9 - (-13) = 4$, não $5$).
</details>

---

### Q05 (CEDERJ 2025.1 — Q31) — Álgebra (Soma e Produto)
Os números reais $x$ e $y$ são tais que $\dfrac{1}{x} + \dfrac{1}{y} = 5$ e $\dfrac{1}{x} \cdot \dfrac{1}{y} = 6$.
Para tais $x$ e $y$, $|x - y|$ é igual a:
- **(A)** $\frac{1}{6}$
- **(B)** $\frac{1}{3}$
- **(C)** $\frac{2}{3}$
- **(D)** $1$

<details>
<summary>✅ Ver Gabarito Comentado</summary>

**Passo a passo:**
1. Chame $u = \frac{1}{x}$ e $v = \frac{1}{y}$. Queremos dois números com **soma 5** e **produto 6** → são **2 e 3**!
2. Então $x = \frac{1}{2}$ e $y = \frac{1}{3}$ (ou vice-versa).
3. $|x - y| = \left|\frac{1}{2} - \frac{1}{3}\right| = \frac{3 - 2}{6} = \mathbf{\frac{1}{6}}$.

- 🔵 **(A) $\frac{1}{6}$ — CORRETA.**
- 🔴 **(B), (C), (D) — ERRADAS:** quem confunde $|u - v| = |3 - 2| = 1$ (D) esquece de inverter para achar $x$ e $y$!
</details>

---

# 🧩 TEMA 2: FUNÇÕES E GEOMETRIA ANALÍTICA — RETAS, PARÁBOLAS E DOMÍNIO (4 questões)

## 🎓 Aula Dinâmica do Tema

### 1. Função do 1º Grau (Reta): $f(x) = ax + b$
- **$b$ (coeficiente linear):** onde a reta corta o **eixo Y** (basta fazer $x = 0$).
- **$a$ (coeficiente angular / inclinação):** $a = \dfrac{y_2 - y_1}{x_2 - x_1}$.
- **Raiz (zero da função):** onde corta o **eixo X** → faça $f(x) = 0$ e isole o $x$!
- **Retas Paralelas:** têm a **mesma inclinação**!
  - **Super macete:** uma reta paralela a $2x - 3y = 4$ tem EXATAMENTE a mesma cara à esquerda: **$2x - 3y = k$**! Para achar $k$, só substitua o ponto dado $(x_0, y_0)$!

### 2. Função do 2º Grau (Parábola): $f(x) = ax^2 + bx + c$
- **Forma fatorada (a mais rápida quando você sabe as raízes $r_1$ e $r_2$):**
  $$f(x) = a(x - r_1)(x - r_2)$$
- **Simetria do Vértice:** o $x$ do vértice ($x_V$) fica **EXATAMENTE NO MEIO** das raízes: $x_V = \dfrac{r_1 + r_2}{2}$.
- **Imagem da parábola:**
  - Se a imagem é $(-\infty, \mathbf{9}]$, a parábola tem boca para baixo ($a < 0$) e o **ponto máximo** é $y_V = \mathbf{9}$!
  - Se a imagem fosse $[9, +\infty)$, a boca seria para cima ($a > 0$) e o mínimo seria $9$.

### 3. Domínio de Funções (O que é PROIBIDO na Matemática Real!)
Para achar o **domínio** (quais valores de $x$ podem entrar na função), confira só **3 proibições**:
1. **Divisão por zero:** denominador $\neq 0$.
2. **Raiz de índice par ($\sqrt{\ \ \ }$):** o que está **dentro da raiz** precisa ser **$\ge 0$**!
3. **Logaritmo ($\log_a b$):** o que está dentro ($b$) precisa ser **$> 0$**.

---

## 📝 Questões Reais do Tema 2

### Q06 (CEDERJ 2025.2 — Q32) — Função Afim
Seja $f : \mathbb{R} \to \mathbb{R}$ a função afim (função polinomial de grau 1) cujo gráfico contém os pontos $(0,3)$ e $(-1,5)$. O gráfico dessa função intercepta o eixo X no ponto de abscissa:
- **(A)** $\frac{3}{2}$
- **(B)** $-\frac{3}{2}$
- **(C)** $\frac{2}{3}$
- **(D)** $-\frac{2}{3}$

<details>
<summary>✅ Ver Gabarito Comentado</summary>

**Passo a passo:**
1. Como passa por $(0, 3)$, temos $b = 3$. Então $f(x) = ax + 3$.
2. Substitui $(-1, 5)$: $a(-1) + 3 = 5 \Rightarrow -a = 2 \Rightarrow a = -2$. Logo $f(x) = -2x + 3$.
3. Corta eixo X quando $f(x) = 0$: $-2x + 3 = 0 \Rightarrow 2x = 3 \Rightarrow x = \mathbf{\frac{3}{2}}$.

- 🔵 **(A) $\frac{3}{2}$ — CORRETA.**
- 🔴 **(B) $-\frac{3}{2}$ — ERRADA:** erro de sinal ao passar o $-2x$.
- 🔴 **(C) e (D) — ERRADAS:** inverteu fração ($2/3$ em vez de $3/2$).
</details>

---

### Q07 (CEDERJ 2025.1 — Q32) — Geometria Analítica (Retas Paralelas)
Em um sistema de coordenadas cartesianas fixado, considere a reta $r$ que contém o ponto $(1,-2)$ e é paralela à reta $2x - 3y = 4$. Tal reta $r$ também contém o ponto:
- **(A)** $\left(3, \frac{2}{3}\right)$
- **(B)** $\left(3, -\frac{2}{3}\right)$
- **(C)** $\left(-\frac{8}{3}, 0\right)$
- **(D)** $\left(0, \frac{4}{3}\right)$

<details>
<summary>✅ Ver Gabarito Comentado</summary>

**Passo a passo (macete da reta paralela):**
1. Paralela a $2x - 3y = 4$ tem a cara: $2x - 3y = k$.
2. Contém $(1, -2)$: $2(1) - 3(-2) = k \Rightarrow 2 + 6 = 8 \Rightarrow k = 8$. Logo $r: \mathbf{2x - 3y = 8}$.
3. Teste as alternativas em $2x - 3y = 8$:
   - **(B)** $(3, -2/3)$: $2(3) - 3(-2/3) = 6 + 2 = \mathbf{8}$! Bateu!

- 🔵 **(B) $(3, -\frac{2}{3})$ — CORRETA.**
- 🔴 **(A)** dá $6 - 2 = 4 \neq 8$ (esse ponto está na reta antiga!).
- 🔴 **(C)** dá $-16/3 \neq 8$.
- 🔴 **(D)** dá $-4 \neq 8$.
</details>

---

### Q08 (CEDERJ 2026.2 — Q32) — Função Quadrática
A função quadrática, $f : \mathbb{R} \to \mathbb{R}$, é tal que sua imagem é o intervalo $(-\infty, 9]$ e $f(0) = f(3) = 0$. Nessas condições, a soma $f(1) + f(2)$ é o número:
- **(A)** 0
- **(B)** 2
- **(C)** 8
- **(D)** 16

<details>
<summary>✅ Ver Gabarito Comentado</summary>

**Passo a passo:**
1. Raízes são $0$ e $3$ → forma fatorada: $f(x) = a \cdot x \cdot (x - 3)$.
2. O vértice fica bem no meio de $0$ e $3$: $x_V = \frac{3}{2}$, e o máximo da imagem é $y_V = 9$.
3. Substitui $x = \frac{3}{2}$: $f(3/2) = a \cdot \frac{3}{2} \cdot \left(-\frac{3}{2}\right) = 9 \Rightarrow -\frac{9}{4}a = 9 \Rightarrow a = -4$.
4. Logo $f(x) = -4x(x - 3)$:
   - $f(1) = -4(1)(-2) = 8$
   - $f(2) = -4(2)(-1) = 8$
   - Soma: $8 + 8 = \mathbf{16}$!

- 🔵 **(D) 16 — CORRETA.**
- 🔴 **(C) 8 — ERRADA:** esqueceu de somar $f(1) + f(2)$ e parou só em $f(1) = 8$!
- 🔴 **(A) e (B) — ERRADAS:** erros na obtenção de $a$.
</details>

---

### Q09 (CEDERJ 2026.1 — Q34) — Domínio de Função com Raízes
O domínio da função de variável real $x$, $f(x) = \sqrt{|x| - \sqrt{x^2 - 1}}$, é a união dos intervalos:
- **(A)** $(-\infty, -1] \cup (0, 1]$
- **(B)** $(-\infty, -1] \cup [1, \infty)$
- **(C)** $[-1, 0) \cup [1, \infty)$
- **(D)** $(-\infty, 0) \cup (0, \infty)$

<details>
<summary>✅ Ver Gabarito Comentado</summary>

**Passo a passo (regra: dentro da raiz $\ge 0$):**
1. Raiz de dentro: $x^2 - 1 \ge 0 \Rightarrow x^2 \ge 1 \Rightarrow x \le -1$ ou $x \ge 1$.
2. Raiz de fora: $|x| - \sqrt{x^2 - 1} \ge 0 \Rightarrow |x| \ge \sqrt{x^2 - 1}$.
   - Como $|x| = \sqrt{x^2}$, e $x^2$ é sempre maior que $x^2 - 1$, isso é **sempre verdade** sempre que $x^2 - 1 \ge 0$!
3. Logo vale tudo em $(-\infty, -1] \cup [1, \infty)$.

*(Atalho de prova: teste $x = 0,5$ → $\sqrt{0,25 - 1} = \sqrt{-0,75}$ não existe! Já elimina A, C e D na hora! Só sobra B!)*

- 🔵 **(B) $(-\infty, -1] \cup [1, \infty)$ — CORRETA.**
- 🔴 **(A), (C), (D) — ERRADAS:** todas incluem números entre $-1$ e $1$ (como $0,5$ ou $-0,5$), onde $x^2 - 1$ fica negativo!
</details>

---

# 🧩 TEMA 3: EXPONENCIAL E LOGARITMOS (4 questões — CAIU EM 100% DAS PROVAS!)

## 🎓 Aula Dinâmica do Tema

### 1. Equação Exponencial (2 Tipos que Caem no CEDERJ)
- **Tipo A — Mesma base:** transforme tudo em potências de $2$ ou $3$ (ex.: $4 = 2^2$, $8 = 2^3$, $9 = 3^2$, $\sqrt{a} = a^{1/2}$, $\frac{1}{a^n} = a^{-n}$) e **iguale os expoentes**!
- **Tipo B — Disfarçada de 2º grau:** aparece $4^x$ junto com $2^x$!
  - Como $4^x = (2^2)^x = (2^x)^2$, faça a troca **$y = 2^x$** → vira uma equação do 2º grau normal ($ay^2 + by + c = 0$)!

### 2. Logaritmo Sem Medo
$$\log_a b = x \iff a^x = b$$
Leia assim: **"Que expoente eu coloco em $a$ para virar $b$?"**
- $\log_2 8 = 3$ (pois $2^3 = 8$)
- $\log_2 (1/2) = -1$ (pois $2^{-1} = 1/2$)

### 3. As 5 Regras de Ouro dos Logaritmos
1. **Log de 1 é sempre ZERO:** $\log_a 1 = 0$
2. **Base igual ao número dá UM:** $\log_a a = 1$
3. **Multiplicação vira SOMA:** $\log_a(x \cdot y) = \log_a x + \log_a y$
4. **Divisão vira SUBTRAÇÃO:** $\log_a\!\left(\frac{x}{y}\right) = \log_a x - \log_a y$
5. **Expoente cai multiplicando ("regra do tombo"):** $\log_a(x^n) = n \cdot \log_a x$

---

## 📝 Questões Reais do Tema 3

### Q10 (CEDERJ 2025.2 — Q36) — Exponencial + Logaritmo
Sendo $b$ o número real que satisfaz a igualdade $9^{b+\frac{1}{2}} = 3^5$, o valor de $b - \log_2(4)$ é:
- **(A)** 4
- **(B)** 3
- **(C)** 1
- **(D)** 0

<details>
<summary>✅ Ver Gabarito Comentado</summary>

**Passo a passo:**
1. $9^{b+1/2} = (3^2)^{b+1/2} = 3^{2b+1} = 3^5 \Rightarrow 2b + 1 = 5 \Rightarrow b = 2$.
2. $\log_2(4) = 2$ (pois $2^2 = 4$).
3. $b - \log_2(4) = 2 - 2 = \mathbf{0}$.

- 🔵 **(D) 0 — CORRETA.**
- 🔴 **(A), (B), (C) — ERRADAS:** erros ao multiplicar o expoente $2 \cdot (b + 1/2)$ ou ao calcular $\log_2 4$.
</details>

---

### Q11 (CEDERJ 2025.1 — Q34) — Exponencial com Raiz + Logaritmo
Existe um número real $x$ que satisfaz a igualdade: $\sqrt{8^{x-1}} = \dfrac{1}{4^x}$.
Para tal $x$, $\log_3(x)$ é igual a:
- **(A)** $-\log_3(4)$
- **(B)** $1 - \log_3(4)$
- **(C)** $-\log_3(7)$
- **(D)** $1 - \log_3(7)$

<details>
<summary>✅ Ver Gabarito Comentado</summary>

**Passo a passo (coloque tudo na base 2!):**
1. $8 = 2^3$ e raiz quadrada = expoente $\frac{1}{2}$ → lado esquerdo: $2^{\frac{3(x-1)}{2}}$.
2. $\frac{1}{4^x} = (2^2)^{-x} = 2^{-2x}$.
3. Iguale os expoentes: $\frac{3x - 3}{2} = -2x \Rightarrow 3x - 3 = -4x \Rightarrow 7x = 3 \Rightarrow x = \frac{3}{7}$.
4. Agora use a regra da divisão no log:
   $$\log_3\!\left(\frac{3}{7}\right) = \log_3(3) - \log_3(7) = \mathbf{1 - \log_3(7)}$$

- 🔵 **(D) $1 - \log_3(7)$ — CORRETA.**
- 🔴 **(A) e (B) — ERRADAS:** erro de sinal na equação (fez $4x - 3x = x$ ou $4$ em vez de $7$).
- 🔴 **(C) $-\log_3(7)$ — ERRADA:** esqueceu que $\log_3(3) = 1$, não $0$!
</details>

---

### Q12 (CEDERJ 2026.2 — Q36) — Exponencial do 2º Grau + Logaritmo
A equação exponencial $6 \cdot 4^x - 5 \cdot 2^x + 1 = 0$ possui duas raízes reais. A soma dessas raízes é:
- **(A)** $-1 - \log_2(3)$
- **(B)** $1 + \log_2(3)$
- **(C)** $\dfrac{-5}{6}$
- **(D)** $\dfrac{5}{6}$

<details>
<summary>✅ Ver Gabarito Comentado</summary>

**Passo a passo (troque $y = 2^x$!):**
1. $6y^2 - 5y + 1 = 0$.
   - Bhaskara: $\Delta = 25 - 24 = 1 \Rightarrow y = \frac{5 \pm 1}{12} \Rightarrow y_1 = \frac{1}{2}$ e $y_2 = \frac{1}{3}$.
2. Volte para $2^x$:
   - $2^{x_1} = \frac{1}{2} \Rightarrow x_1 = -1$.
   - $2^{x_2} = \frac{1}{3} \Rightarrow x_2 = \log_2(1/3) = -\log_2(3)$.
3. Soma: $x_1 + x_2 = \mathbf{-1 - \log_2(3)}$.
*(Atalho ninja: $2^{x_1 + x_2} = y_1 \cdot y_2 = \frac{c}{a} = \frac{1}{6} \Rightarrow x_1 + x_2 = \log_2(1/6) = -\log_2(2 \cdot 3) = -1 - \log_2 3$!)*

- 🔵 **(A) $-1 - \log_2(3)$ — CORRETA.**
- 🔴 **(B) — ERRADA:** sinal trocado (esqueceu que é $1/6$, expoente negativo).
- 🔴 **(C) e (D) — ERRADAS:** pegadinha de usar $-b/a = 5/6$ direto sem lembrar que isso é a soma de $2^{x_1} + 2^{x_2}$, não de $x_1 + x_2$!
</details>

---

### Q13 (CEDERJ 2026.1 — Q36) — Propriedades dos Logaritmos
Usando-se as propriedades dos logaritmos, é possível concluir que o valor da expressão $\dfrac{\log_2 \sqrt{32} - \log_{32}(1) + \log_{\frac{1}{2}}\left(\frac{1}{2}\right)}{\log_3(3 + \sqrt{3}) - \log_3(1 + \sqrt{3})}$ é igual a:
- **(A)** 5
- **(B)** 6
- **(C)** 7
- **(D)** 14

<details>
<summary>✅ Ver Gabarito Comentado</summary>

**Passo a passo (um pedaço por vez!):**
1. **Numerador:**
   - $\log_2 \sqrt{32} = \log_2(2^{5/2}) = \frac{5}{2}$
   - $\log_{32}(1) = 0$
   - $\log_{1/2}(1/2) = 1$
   - Soma em cima = $\frac{5}{2} - 0 + 1 = \frac{7}{2}$.
2. **Denominador (subtração vira divisão!):**
   - $\log_3\!\left(\dfrac{3 + \sqrt{3}}{1 + \sqrt{3}}\right)$ → coloque $\sqrt{3}$ em evidência em cima: $3 + \sqrt{3} = \sqrt{3}(\sqrt{3} + 1)$!
   - Corta $(\sqrt{3} + 1)$! Fica $\log_3(\sqrt{3}) = \log_3(3^{1/2}) = \frac{1}{2}$!
3. **Divisão final:** $\dfrac{7/2}{1/2} = \mathbf{7}$.

- 🔵 **(C) 7 — CORRETA.**
- 🔴 **(A) 5 — ERRADA:** esqueceu de somar o $+1$ de $\log_{1/2}(1/2)$.
- 🔴 **(B) 6 e (D) 14 — ERRADAS:** erros na simplificação das frações.
</details>

---

# 🧩 TEMA 4: PROBABILIDADE, COMBINATÓRIA E CONTAGEM (5 questões — CAIU EM 100% DAS PROVAS!)

## 🎓 Aula Dinâmica do Tema

### 1. Probabilidade (Os 3 Padrões do CEDERJ)
$$P = \frac{\text{casos favoráveis}}{\text{total de casos}}$$
- **Padrão 1 — "OU" (União):** conte os de A + os de B e **NÃO conte os repetidos duas vezes** (tire a interseção)!
- **Padrão 2 — "PELO MENOS UM":** use o complemento:
  $$P(\text{pelo menos 1}) = 1 - P(\text{NENHUM})$$
- **Padrão 3 — Sorteio em dupla (2 pessoas):** sorteie a 1ª pessoa (qualquer uma serve, chance 1) e veja quantas opções restam para a 2ª pessoa formar o par certo!

### 2. Análise Combinatória — Permutação com Bloco Unido
- $n$ pessoas em fila: $n! = n \cdot (n-1) \cdot \dots \cdot 1$.
  - Decore os fatoriais rápidos: $5! = 120$, $6! = 720$, $7! = 5040$, $8! = 40320$.
- **Regra do "NÃO FICA SEPARADO":** amarre o casal junto como **1 pessoa só**!
  - Ex.: 8 pessoas com 1 casal junto = **7 blocos** ($7! = 5040$) × **$2!$** (o casal pode trocar entre si: A-B ou B-A) = **$10.080$**!

### 3. Contagem de Múltiplos (Progressão Aritmética)
Quantos múltiplos de $k$ existem entre $A$ e $B$?
- Ache o **1º múltiplo** ($a_1$) e o **último múltiplo** ($a_n$), depois use:
  $$\text{Quantidade} = \frac{a_n - a_1}{k} + 1$$
  *(Ou divida $B$ por $k$ e $A$ por $k$, pegue a parte inteira e subtraia!)*

---

## 📝 Questões Reais do Tema 4

### Q14 (CEDERJ 2026.1 — Q33) — Probabilidade (Múltiplos de 2 ou 3)
Escolhendo-se, aleatoriamente, um número inteiro maior que 1 e menor que 15, a probabilidade de esse número ser múltiplo de 2 ou de 3 é de:
- **(A)** $\frac{4}{15}$
- **(B)** $\frac{4}{13}$
- **(C)** $\frac{9}{15}$
- **(D)** $\frac{9}{13}$

<details>
<summary>✅ Ver Gabarito Comentado</summary>

**Passo a passo (com poucos números, escreva na mão — leva 10 segundos!):**
1. Inteiros **maiores que 1 e menores que 15:** $\{2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14\}$ → **Total = 13 números** (atenção: 1 e 15 NÃO entram!).
2. Circule os múltiplos de 2 ou 3: **2, 3, 4, 6, 8, 9, 10, 12, 14** → **9 números**!
3. Probabilidade = $\mathbf{\frac{9}{13}}$.

- 🔵 **(D) $\frac{9}{13}$ — CORRETA.**
- 🔴 **(C) $\frac{9}{15}$ — ERRADA:** pegadinha de colocar 15 no denominador (esqueceu que 1 e 15 estão fora!).
- 🔴 **(A) e (B) — ERRADAS:** 4 é a quantidade dos que NÃO são múltiplos (5, 7, 11, 13).
</details>

---

### Q15 (CEDERJ 2026.2 — Q35) — Probabilidade ("Pelo menos um")
Devido à herança genética de pais e avós, sabe-se que a probabilidade de o filho de certo casal nascer com olhos azuis é $1/4$. Se o casal tiver dois filhos, a probabilidade de **pelo menos** um deles ter olhos azuis é:
- **(A)** $1/16$
- **(B)** $2/16$
- **(C)** $7/16$
- **(D)** $8/16$

<details>
<summary>✅ Ver Gabarito Comentado</summary>

**Passo a passo:**
1. Chance de NÃO ter olho azul = $1 - \frac{1}{4} = \frac{3}{4}$.
2. Chance de **nenhum dos dois** ter olho azul = $\frac{3}{4} \times \frac{3}{4} = \frac{9}{16}$.
3. Chance de **pelo menos um** = $1 - \frac{9}{16} = \mathbf{\frac{7}{16}}$.

- 🔵 **(C) $7/16$ — CORRETA.**
- 🔴 **(A) $1/16$ — ERRADA:** é a chance de AMBOS terem olhos azuis ($\frac{1}{4}\times\frac{1}{4}$).
- 🔴 **(D) $8/16$ — ERRADA:** pegadinha de somar $\frac{1}{4}+\frac{1}{4}=\frac{1}{2}$ (esquece de descontar a interseção $1/16$).
- 🔴 **(B) $2/16$ — ERRADA:** erro de conta.
</details>

---

### Q16 (CEDERJ 2025.1 — Q35) — Probabilidade (Sorteio de Casais)
Oito casais (marido e mulher) foram escolhidos para serem padrinhos de uma festa de casamento. Duas dessas 16 pessoas serão escolhidas por sorteio para discursarem para os noivos.
A probabilidade de as duas pessoas escolhidas serem marido e mulher é:
- **(A)** $\frac{1}{8}$
- **(B)** $\frac{1}{16}$
- **(C)** $\frac{1}{15}$
- **(D)** $\frac{1}{30}$

<details>
<summary>✅ Ver Gabarito Comentado</summary>

**Passo a passo (super rápido!):**
1. Sorteia a **1ª pessoa** entre as 16: qualquer uma serve (probabilidade = $1$).
2. Sobram **15 pessoas** no chapéu. Dessas 15, quantas são o cônjuge da 1ª pessoa? **Apenas 1**!
3. Logo, a probabilidade é $\mathbf{\frac{1}{15}}$!

- 🔵 **(C) $\frac{1}{15}$ — CORRETA.**
- 🔴 **(A) $\frac{1}{8}$ — ERRADA:** erro de pensar "são 8 casais, então 1/8".
- 🔴 **(B) $\frac{1}{16}$ — ERRADA:** esqueceu que a 1ª pessoa já saiu do sorteio (sobram 15, não 16).
- 🔴 **(D) $\frac{1}{30}$ — ERRADA:** esqueceu que a ordem do casal não importa (pode sair marido depois mulher ou mulher depois marido).
</details>

---

### Q17 (CEDERJ 2025.2 — Q33) — Análise Combinatória (Casal Junto)
Uma fileira horizontal de cadeiras em um auditório tem 8 cadeiras. O número de maneiras distintas que 8 pessoas, dentre elas um casal, podem sentar-se nas cadeiras dessa fileira, de modo que o casal não fique separado, é igual a:
- **(A)** 40320
- **(B)** 10080
- **(C)** 5040
- **(D)** 2520

<details>
<summary>✅ Ver Gabarito Comentado</summary>

**Passo a passo (regra do bloquinho):**
1. Amarre o casal em 1 bloco só → temos **7 blocos** (6 pessoas soltas + 1 bloco do casal).
2. Permutação dos 7 blocos: $7! = 5040$.
3. O casal pode trocar de lugar dentro do bloco ($2! = 2$).
4. Total: $5040 \times 2 = \mathbf{10.080}$.

- 🔵 **(B) 10080 — CORRETA.**
- 🔴 **(A) 40320 — ERRADA:** é $8!$ (sem a restrição de ficarem juntos).
- 🔴 **(C) 5040 — ERRADA:** pegadinha clássica de esquecer de multiplicar por $2!$ (a troca interna do casal).
- 🔴 **(D) 2520 — ERRADA:** dividiu por 2 em vez de multiplicar.
</details>

---

### Q18 (CEDERJ 2025.2 — Q35) — Contagem de Múltiplos (PA)
O número de múltiplos de 15 compreendidos entre 1513 e 3436 é igual a:
- **(A)** 127
- **(B)** 128
- **(C)** 129
- **(D)** 130

<details>
<summary>✅ Ver Gabarito Comentado</summary>

**Passo a passo (método relâmpago da divisão):**
1. Quantos múltiplos de 15 existem até 3436? $3436 \div 15 = 229,\text{algo}$ → **229 múltiplos** (o último é $229 \times 15 = 3435$).
2. Quantos múltiplos de 15 existem até 1513? $1513 \div 15 = 100,\text{algo}$ → **100 múltiplos** (o último antes é $1500$).
3. Entre 1513 e 3436: $229 - 100 = \mathbf{129}$!

- 🔵 **(C) 129 — CORRETA.**
- 🔴 **(B) 128 — ERRADA:** esqueceu o "$+1$" ao usar a fórmula de PA ($\frac{3435 - 1515}{15} + 1 = 128 + 1 = 129$).
- 🔴 **(A) e (D) — ERRADAS:** erros de arredondamento/contagem.
</details>

---

# 🧩 TEMA 5: GEOMETRIA PLANA E ESPACIAL — ÁREAS, VOLUMES E SEMELHANÇA (4 questões — CAIU EM 100%!)

## 🎓 Aula Dinâmica do Tema

### 1. Fórmulas de Ouro (Decore Só Estas 4!)
| Figura / Sólido | Fórmula |
| :--- | :--- |
| **Retângulo** (lados $a$ e $b$) | Área $= a \cdot b$ |
| **Paralelepípedo** (lados $a, b, c$) | Área Total $= 2(ab + ac + bc)$ \| Volume $= a \cdot b \cdot c$ |
| **Cilindro** (raio $r$, altura $h$) | Volume $= \pi r^2 h$ |
| **Esfera** (raio $r$) | Volume $= \dfrac{4}{3} \pi r^3$ |

### 2. Truque da Proporcionalidade ("proporcionais a 3, 5 e 7")
Sempre que a questão disser *"dimensões proporcionais a 3, 5 e 7"*, escreva:
$$a = 3k, \quad b = 5k, \quad c = 7k$$
Ache $k$ usando o dado da área ou volume, e pronto!

### 3. Regra de Ouro da Semelhança de Sólidos (Pirâmides, Cones, Cubos)
Se dois sólidos são semelhantes e o grande é **$k$ vezes maior na altura/lado** ($k = \frac{H}{h}$):
- **Comprimentos** multiplicam por **$k$**
- **Áreas** multiplicam por **$k^2$**
- **Volumes** multiplicam por **$k^3$**!! *(O CEDERJ ama essa!)*

---

## 📝 Questões Reais do Tema 5

### Q19 (CEDERJ 2025.1 — Q33) — Volume do Cilindro e da Esfera
Um cilindro circular reto de raio e altura com medidas $r\text{ cm}$ e $h\text{ cm}$, respectivamente, tem o mesmo volume de uma esfera cujo raio também mede $r\text{ cm}$.
Nessas condições, a relação $\dfrac{h}{r}$, entre as medidas da altura e do raio do cilindro, é:
- **(A)** $\frac{4}{3}$
- **(B)** $\frac{3}{4}$
- **(C)** $3$
- **(D)** $4$

<details>
<summary>✅ Ver Gabarito Comentado</summary>

**Passo a passo:**
1. $V_{\text{cilindro}} = V_{\text{esfera}} \Rightarrow \pi r^2 h = \frac{4}{3}\pi r^3$.
2. Corta $\pi$ e corta $r^2$ dos dois lados: $h = \frac{4}{3}r \Rightarrow \dfrac{h}{r} = \mathbf{\frac{4}{3}}$.

- 🔵 **(A) $\frac{4}{3}$ — CORRETA.**
- 🔴 **(B) $\frac{3}{4}$ — ERRADA:** inverteu para $r/h$.
- 🔴 **(C) e (D) — ERRADAS:** esqueceu o denominador 3 ou o fator 4 da fórmula da esfera.
</details>

---

### Q20 (CEDERJ 2025.2 — Q34) — Semelhança de Pirâmides (Razão de Volumes)
Uma papelaria vende pirâmides maciças de aço como adereços para escritórios, algumas com 4 cm e outras com 6 cm de altura. Sabendo-se que as pirâmides são semelhantes e que a menor tem volume igual a 12 cm³, calculando-se o volume da maior encontra-se:
- **(A)** 18 cm³
- **(B)** 27 cm³
- **(C)** 40,5 cm³
- **(D)** 60,75 cm³

<details>
<summary>✅ Ver Gabarito Comentado</summary>

**Passo a passo (regra do $k^3$!):**
1. Razão de alturas: $k = \frac{6}{4} = \frac{3}{2} = 1,5$.
2. Razão de **volumes**: $k^3 = \left(\frac{3}{2}\right)^3 = \frac{27}{8}$.
3. Volume maior = $12 \times \frac{27}{8} = \frac{3 \times 27}{2} = \frac{81}{2} = \mathbf{40,5\text{ cm}^3}$.

- 🔵 **(C) 40,5 cm³ — CORRETA.**
- 🔴 **(A) 18 cm³ — ERRADA:** pegadinha de fazer regra de 3 simples com $k$ ($12 \times 1,5 = 18$).
- 🔴 **(B) 27 cm³ — ERRADA:** pegadinha de usar $k^2$ (área!) em vez de $k^3$ ($12 \times 2,25 = 27$).
- 🔴 **(D) 60,75 cm³ — ERRADA:** multiplicou por $k$ uma vez a mais ($k^4$).
</details>

---

### Q21 (CEDERJ 2026.2 — Q34) — Área Total do Paralelepípedo
As dimensões de um paralelepípedo retângulo são proporcionais aos números $3, 5, 7$ e sua área total é $568\text{ cm}^2$. Assim, a soma das dimensões desse paralelepípedo é:
- **(A)** 15 cm
- **(B)** 30 cm
- **(C)** 45 cm
- **(D)** 60 cm

<details>
<summary>✅ Ver Gabarito Comentado</summary>

**Passo a passo:**
1. Lados: $3k, 5k, 7k$. Soma pedida = $(3 + 5 + 7)k = 15k$.
2. Área total: $2(3k\cdot 5k + 3k\cdot 7k + 5k\cdot 7k) = 568$.
   - $2(15k^2 + 21k^2 + 35k^2) = 568 \Rightarrow 2(71k^2) = 568 \Rightarrow 142k^2 = 568$.
   - $k^2 = \frac{568}{142} = 4 \Rightarrow k = 2$.
3. Soma das dimensões = $15 \times 2 = \mathbf{30\text{ cm}}$.

- 🔵 **(B) 30 cm — CORRETA.**
- 🔴 **(A) 15 cm — ERRADA:** esqueceu de multiplicar pelo $k = 2$.
- 🔴 **(C) e (D) — ERRADAS:** erro ao resolver $k^2 = 4$ (usou $k = 4$ na D!).
</details>

---

### Q22 (CEDERJ 2026.1 — Q35) — Área do Retângulo (Moldura)
Para emoldurar uma gravura retangular cujas dimensões são 30 cm e 20 cm, Felipe escolheu uma moldura simples de largura $x$ cm e, com essa escolha, a área da moldura ficou igual à área da gravura.
*(O retângulo externo, gravura + moldura dos 4 lados, tem dimensões $(30 + 2x)$ por $(20 + 2x)$.)*
Assim, o valor de $x$, em centímetros, é:
- **(A)** 2,5
- **(B)** 5
- **(C)** 10
- **(D)** 12,5

<details>
<summary>✅ Ver Gabarito Comentado</summary>

**Passo a passo (com truque de testar as alternativas!):**
1. Área da gravura = $30 \times 20 = 600\text{ cm}^2$.
2. Como a moldura tem a mesma área ($600$), a **Área Total externa** tem que ser $600 + 600 = \mathbf{1200\text{ cm}^2}$!
3. Teste **(B) $x = 5$**: lados externos = $(30 + 10)$ e $(20 + 10) = 40 \times 30 = \mathbf{1200}$! Bateu na hora sem precisar de Bhaskara!

- 🔵 **(B) 5 — CORRETA.**
- 🔴 **(A) 2,5 — ERRADA:** $35 \times 25 = 875 \neq 1200$.
- 🔴 **(C) 10 — ERRADA:** pegadinha de esquecer que $x$ soma nos DOIS lados ($2x$), não só uma vez!
- 🔴 **(D) 12,5 — ERRADA:** dá área bem maior que 1200.
</details>

---

# 🧩 TEMA 6: TRIGONOMETRIA NO CICLO (2 questões — SEMPRE O TRIO 3-4-5!)

## 🎓 Aula Dinâmica do Tema

### 1. As 2 Fórmulas Essenciais
$$\operatorname{sen}^2 x + \cos^2 x = 1 \qquad \text{e} \qquad \operatorname{tg} x = \frac{\operatorname{sen} x}{\cos x}$$

### 2. O Trio Pitagórico Favorito do CEDERJ: **3, 4 e 5**!
Em **ambas** as provas em que caiu trigonometria, apareceu o triângulo **3-4-5**:
- Se um deles é $\frac{3}{5}$ (ou $0,6$), o outro é $\frac{4}{5}$ (ou $0,8$)!
- Se $\operatorname{tg} x = \frac{3}{4}$, então $|\operatorname{sen} x| = \frac{3}{5}$ e $|\cos x| = \frac{4}{5}$!

### 3. Sinais nos 4 Quadrantes (Basta Olhar os Eixos!)
- **Seno = eixo Y (em pé):** positivo em cima (**1º e 2º**), negativo embaixo (**3º e 4º**).
- **Cosseno = eixo X (deitado):** positivo à direita (**1º e 4º**), negativo à esquerda (**2º e 3º**).
- **Tangente = $\text{sen}/\cos$:** positiva quando os dois têm o mesmo sinal (**1º e 3º**), negativa quando têm sinais diferentes (**2º e 4º**).

| Quadrante | Intervalo | $\operatorname{sen}$ | $\cos$ | $\operatorname{tg}$ |
| :---: | :---: | :---: | :---: | :---: |
| **1º Q** | $0$ a $\pi/2$ | $+$ | $+$ | $+$ |
| **2º Q** | $\pi/2$ a $\pi$ | $+$ | $-$ | $-$ |
| **3º Q** | $\pi$ a $3\pi/2$ | $-$ | $-$ | $+$ |
| **4º Q** | $3\pi/2$ a $2\pi$ | $-$ | $+$ | $-$ |

---

## 📝 Questões Reais do Tema 6

### Q23 (CEDERJ 2026.2 — Q33) — 2º Quadrante
Se $x$ é um arco no segundo quadrante tal que $\operatorname{sen}(x) = 0,6$, o valor de $\operatorname{tg}(x)$ é:
- **(A)** $-0,75$
- **(B)** $-0,4$
- **(C)** $0,4$
- **(D)** $0,75$

<details>
<summary>✅ Ver Gabarito Comentado</summary>

**Passo a passo:**
1. $\operatorname{sen} x = 0,6 = \frac{3}{5} \Rightarrow |\cos x| = 0,8 = \frac{4}{5}$.
2. No **2º quadrante**, cosseno é **negativo** → $\cos x = -0,8$.
3. $\operatorname{tg} x = \dfrac{0,6}{-0,8} = -\dfrac{3}{4} = \mathbf{-0,75}$.

- 🔵 **(A) $-0,75$ — CORRETA.**
- 🔴 **(D) $0,75$ — ERRADA:** esqueceu que no 2º quadrante o cosseno (e a tangente) são negativos!
- 🔴 **(B) e (C) — ERRADAS:** erro ao fazer $1 - 0,6 = 0,4$ (esqueceu de elevar ao quadrado!).
</details>

---

### Q24 (CEDERJ 2025.1 — Q36) — 3º Quadrante
O número real $x$ é tal que $\operatorname{tg}(x) = \dfrac{3}{4}$, $\pi < x < \dfrac{3\pi}{2}$.
Com os dados acima, o valor de $\operatorname{sen}(x) + \cos(x)$ é igual a:
- **(A)** $-\frac{7}{5}$
- **(B)** $-\frac{1}{5}$
- **(C)** $\frac{1}{5}$
- **(D)** $\frac{7}{5}$

<details>
<summary>✅ Ver Gabarito Comentado</summary>

**Passo a passo:**
1. $\pi < x < \frac{3\pi}{2}$ é o **3º quadrante** → tanto $\operatorname{sen} x$ quanto $\cos x$ são **NEGATIVOS**!
2. Pelo triângulo 3-4-5 ($\operatorname{tg} = \frac{3}{4}$): $\operatorname{sen} x = -\frac{3}{5}$ e $\cos x = -\frac{4}{5}$.
3. Soma: $-\frac{3}{5} + \left(-\frac{4}{5}\right) = \mathbf{-\frac{7}{5}}$.

- 🔵 **(A) $-\frac{7}{5}$ — CORRETA.**
- 🔴 **(D) $\frac{7}{5}$ — ERRADA:** esqueceu os sinais negativos do 3º quadrante!
- 🔴 **(B) e (C) — ERRADAS:** erro de sinal entre seno e cosseno (subtraiu em vez de somar).
</details>
