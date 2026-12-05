# 📐 Ficha-Relâmpago: Matemática — PESO 2,5 (15 pontos!)

> **Específica de Computação (TSC):** cada questão certa vale **2,5 pontos** (vale 2,5× mais que História/Geo/Bio/Quím!).
> **Não pode zerar!** Acertar **4 de 6** aqui já garante **10,0 pontos**!

---

## 🔥 Os 6 Assuntos que Caíram em TODAS as Provas (2025.1–2026.2)

### 1️⃣ Exponencial e Logaritmo *(caiu em 4 de 4 provas — 100%!)*
**Regra curta:**
- **Exponencial:** deixe a **mesma base** nos dois lados e iguale os expoentes!
  - Ex.: $9^{b + 1/2} = 3^5 \Rightarrow (3^2)^{b+1/2} = 3^5 \Rightarrow 2b + 1 = 5 \Rightarrow b = 2$.
- **Logaritmo:** $\log_a b = x \iff a^x = b$ ("a base elevada ao resultado dá o de dentro").
- **3 propriedades salvadoras:**
  1. $\log_a (1) = 0$ e $\log_a (a) = 1$
  2. $\log_a (x \cdot y) = \log_a x + \log_a y$
  3. $\log_a (x / y) = \log_a x - \log_a y$ e $\log_a (x^n) = n \cdot \log_a x$

**Exemplo real (CEDERJ 2025.2 — Q36):**
> Se $9^{b + \frac{1}{2}} = 3^5$, quanto vale $b - \log_2(4)$?
- Passo 1: $9 = 3^2$, então $3^{2b + 1} = 3^5 \Rightarrow 2b + 1 = 5 \Rightarrow b = 2$.
- Passo 2: $\log_2(4) = 2$ (porque $2^2 = 4$).
- Passo 3: $b - \log_2(4) = 2 - 2 = \mathbf{0}$. *(Gabarito: D)*

---

### 2️⃣ Probabilidade e Contagem *(caiu em 4 de 4 provas — 100%!)*
**Regra curta:**
- **Probabilidade:** $P = \dfrac{\text{o que eu quero}}{\text{total de possibilidades}}$.
- **Palavra mágica "PELO MENOS UM":** faça **$1 - P(\text{NENHUM})$**! É 10× mais fácil!
- **Juntos na fila (Combinatória):** cole o casal num "bloquinho só" → conte os blocos e multiplique por $2!$ (porque o casal pode trocar de lugar entre si).

**Exemplo real (CEDERJ 2026.2 — Q35):**
> Chance de um filho ter olhos azuis é $1/4$. Se o casal tiver 2 filhos, qual a chance de **pelo menos um** ter olhos azuis?
- Passo 1: Chance de **NÃO** ter olho azul = $3/4$.
- Passo 2: Chance de **nenhum dos dois** ter olho azul = $\frac{3}{4} \times \frac{3}{4} = \frac{9}{16}$.
- Passo 3: Pelo menos um = $1 - \frac{9}{16} = \mathbf{\frac{7}{16}}$. *(Gabarito: C)*

---

### 3️⃣ Aritmética Rápida: Porcentagem, Média e Sistema 1º Grau *(4 de 4 provas!)*
**Regra curta:**
- **Desconto/gasto sucessivo:** nunca some as porcentagens! Multiplique o que **sobra**!
  - Gastou 20% → sobra **80%** ($0,8$). Gastou 20% do resto → $0,8 \times 0,8 = 0,64$ (**64%**)!
- **Média aritmética:** $\text{Soma} = \text{Média} \times \text{Quantidade}$.

**Exemplo real (CEDERJ 2026.1 — Q32):**
> Lúcia gastou 20% no mercado e depois 20% do que restou na farmácia. Sobrou quanto % do inicial?
- Comece imaginando **R\$ 100**!
- Mercado (-20%): sobra **R\$ 80**.
- Farmácia (-20% de 80 = -16): sobra $80 - 16 = \mathbf{64}$ → **64%**. *(Gabarito: C)*

---

### 4️⃣ Funções e Retas (1º e 2º grau) *(4 de 4 provas!)*
**Regra curta:**
- **Função do 1º grau:** $f(x) = ax + b$.
  - $b$ = onde corta o eixo Y ($x = 0$).
  - Raiz (corta eixo X): faça $f(x) = 0$.
  - **Retas paralelas:** têm o **mesmo coeficiente angular** (mesmo "$2x - 3y = k$", só muda o número $k$ no final!).
- **Função do 2º grau:** $f(x) = a(x - r_1)(x - r_2)$. O vértice (máximo/mínimo) fica **bem no meio das duas raízes**!

**Exemplo real (CEDERJ 2025.2 — Q32):**
> Função afim passa por $(0, 3)$ e $(-1, 5)$. Onde corta o eixo X?
- Passo 1: Passa por $(0, 3) \Rightarrow b = 3$.
- Passo 2: Em $(-1, 5)$: $a(-1) + 3 = 5 \Rightarrow -a = 2 \Rightarrow a = -2$. Logo $f(x) = -2x + 3$.
- Passo 3: Corta eixo X quando $f(x) = 0$: $-2x + 3 = 0 \Rightarrow x = \mathbf{\frac{3}{2}}$. *(Gabarito: A)*

---

### 5️⃣ Geometria (Áreas, Volumes e Semelhança) *(4 de 4 provas!)*
**4 fórmulas que salvam tudo:**
- **Retângulo:** $A = b \cdot h$
- **Cilindro:** $V = \pi r^2 h$
- **Esfera:** $V = \frac{4}{3}\pi r^3$
- **Sólidos semelhantes (razão de alturas = $k$):**
  - Áreas multiplicam por $k^2$
  - **Volumes multiplicam por $k^3$!**

**Exemplo real (CEDERJ 2025.1 — Q33):**
> Cilindro (raio $r$, altura $h$) tem o mesmo volume da esfera (raio $r$). Quanto vale $h/r$?
- $\pi r^2 h = \frac{4}{3} \pi r^3$ → corta $\pi$ e corta $r^2$ dos dois lados → $h = \frac{4}{3} r \Rightarrow \dfrac{h}{r} = \mathbf{\frac{4}{3}}$. *(Gabarito: A)*

---

### 6️⃣ Trigonometria no Ciclo *(2 de 4 provas — sempre triângulo 3-4-5!)*
**Regra curta:**
- $\operatorname{sen}^2 x + \cos^2 x = 1$ e $\operatorname{tg} x = \dfrac{\operatorname{sen} x}{\cos x}$.
- **Truque 3-4-5:** se $\operatorname{sen} = 0,6 = \frac{3}{5}$, então $|\cos| = 0,8 = \frac{4}{5}$!
- **Sinal nos quadrantes:**
  - **2º quadrante:** $\operatorname{sen} (+)$, $\cos (-)$, $\operatorname{tg} (-)$
  - **3º quadrante:** $\operatorname{sen} (-)$, $\cos (-)$, $\operatorname{tg} (+)$

**Exemplo real (CEDERJ 2026.2 — Q33):**
> $x$ no 2º quadrante com $\operatorname{sen} x = 0,6$. Quanto vale $\operatorname{tg} x$?
- Passo 1: Pelo trio 3-4-5, $|\cos x| = 0,8$. No 2º quadrante, cosseno é negativo → $\cos x = -0,8$.
- Passo 2: $\operatorname{tg} x = \dfrac{0,6}{-0,8} = -\dfrac{6}{8} = \mathbf{-0,75}$. *(Gabarito: A)*
