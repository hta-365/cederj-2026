# ⚡ PROVÃO 03 — FÍSICA (PESO 2,5 | 15 Pontos | 24 Questões Reais)

> **ESPECÍFICA DE COMPUTAÇÃO (TSC):** Cada acerto vale **2,5 pontos**! **Não pode zerar!**
> **Segredo do CEDERJ:** Quase não há contas gigantes — a banca testa **conceitos claros** e **comparação de razões** ($A/B$).

---

# 🧩 TEMA 1: CINEMÁTICA — VELOCIDADE, ACELERAÇÃO, QUEDA LIVRE E ENCONTROS (4 questões)

## 🎓 Aula Dinâmica do Tema

### 1. Movimento Uniforme (MU — velocidade constante)
$$v_m = \frac{\Delta S_{\text{total}}}{\Delta t_{\text{total}}} \qquad \text{ou} \qquad \Delta S = v \cdot t$$
- **Pegadinha clássica:** se o corpo faz 2 trechos diferentes, **NUNCA** faça a média das velocidades! Some as distâncias totais e divida pela soma dos tempos totais!

### 2. Aceleração Média e MUV (aceleração constante)
$$a_m = \frac{v_{\text{final}} - v_{\text{inicial}}}{\Delta t}$$
- **Pegadinha genial do CEDERJ:** se alguém **sai parado** ($v_i = 0$) e **para de novo no final** ($v_f = 0$), a aceleração média no trajeto inteiro é **ZERO** ($0 - 0 = 0$), mesmo que tenha acelerado no meio!
- **Distância no MUV saindo do repouso ($v_0 = 0$):**
  $$\Delta S = \frac{a \cdot t^2}{2}$$

### 3. Queda Livre e Lançamento Vertical (Sem Resistência do Ar)
- A **aceleração é SEMPRE a gravidade ($g$)** apontando para baixo — tanto subindo, quanto parado no topo, quanto descendo! Nunca muda!
- **Conservação de velocidade:** se você joga uma bola para cima de uma altura $h$, quando ela volta e passa de novo pela altura $h$ descendo, já passa com velocidade (não zero!), então chega ao chão **mais rápida** do que se tivesse apenas sido solta do repouso da mesma altura $h$!

---

## 📝 Questões Reais do Tema 1

### Q01 (CEDERJ 2025.1 — Q13) — Velocidade Média
Um atleta percorreu 100 m em 50 s e, a seguir, 900 m em 150 s. O valor da sua velocidade média no trajeto foi:
- **(A)** 4,0 m/s
- **(B)** 5,0 m/s
- **(C)** 6,0 m/s
- **(D)** 8,0 m/s

<details>
<summary>✅ Ver Gabarito Comentado</summary>

**Passo a passo:**
- $\Delta S_{\text{total}} = 100 + 900 = 1000\text{ m}$
- $\Delta t_{\text{total}} = 50 + 150 = 200\text{ s}$
- $v_m = \dfrac{1000}{200} = \mathbf{5,0\text{ m/s}}$.

- 🔵 **(B) 5,0 m/s — CORRETA.**
- 🔴 **(A) 4,0 m/s — ERRADA:** pegadinha de fazer média das velocidades ($2$ e $6 \Rightarrow \frac{2+6}{2}=4$)!
- 🔴 **(C) 6,0 m/s — ERRADA:** é só a velocidade do 2º trecho ($900/150$).
- 🔴 **(D) 8,0 m/s — ERRADA:** somou as duas velocidades ($2 + 6$).
</details>

---

### Q02 (CEDERJ 2026.1 — Q13) — Velocidade Média e Aceleração Média
Um ciclista está parado em um sinal de trânsito. Após o sinal abrir, ele pedala sua bicicleta em linha reta e para no sinal seguinte, percorrendo uma distância de $5\times 10^2\text{ m}$ em $1\times 10^2\text{ s}$. A velocidade média $v$ e a aceleração média $a$ do ciclista durante esse percurso foram, respectivamente:
- **(A)** $v = 0$ e $a = 0$
- **(B)** $v = 5\text{ m/s}$ e $a = 0$
- **(C)** $v = 5\text{ m/s}$ e $a = 0{,}05\text{ m/s}^2$
- **(D)** $v = 5\text{ m/s}$ e $a = 0{,}1\text{ m/s}^2$

<details>
<summary>✅ Ver Gabarito Comentado</summary>

**Passo a passo:**
1. $v_m = \dfrac{500}{100} = 5\text{ m/s}$.
2. Ele **estava parado** ($v_i = 0$) e **parou no final** ($v_f = 0$) → $a_m = \dfrac{0 - 0}{100} = \mathbf{0}$!

- 🔵 **(B) $v = 5\text{ m/s}$ e $a = 0$ — CORRETA.**
- 🔴 **(A) — ERRADA:** houve deslocamento de 500 m, então $v_m \neq 0$.
- 🔴 **(C) e (D) — ERRADAS:** pegadinha de dividir $v_m$ pelo tempo ($5/100 = 0,05$) — aceleração média usa $\Delta v$, não $v_m$!
</details>

---

### Q03 (CEDERJ 2025.2 — Q13) — Queda Livre e Lançamento Vertical
Uma bola de gude é abandonada de uma certa altura e cai, em queda livre, até atingir o solo. Imediatamente antes de atingir o solo, o módulo da sua velocidade é $v_1$ e o da sua aceleração é $a_1$. Posteriormente, essa bola é arremessada verticalmente para cima, a partir da mesma altura em que ela havia sido abandonada anteriormente. Nesse caso, imediatamente antes de ela atingir o solo, o módulo da sua velocidade é $v_2$ e o da sua aceleração é $a_2$.
Considerando desprezível a resistência do ar, as relações entre $v_2$ e $v_1$ e entre $a_2$ e $a_1$ são:
- **(A)** $v_2 = v_1$ e $a_2 = a_1$
- **(B)** $v_2 > v_1$ e $a_2 = a_1$
- **(C)** $v_2 = v_1$ e $a_2 > a_1$
- **(D)** $v_2 > v_1$ e $a_2 > a_1$

<details>
<summary>✅ Ver Gabarito Comentado</summary>

**Passo a passo:**
1. **Aceleração:** sem ar, a única força é o peso → a aceleração é sempre $g$ → **$a_2 = a_1$**.
2. **Velocidade:** arremessada para cima, ela sobe mais alto e depois cai de uma altura maior (ou volta ao ponto inicial já com velocidade inicial $\neq 0$) → chega ao solo mais rápida → **$v_2 > v_1$**.

- 🔵 **(B) $v_2 > v_1$ e $a_2 = a_1$ — CORRETA.**
- 🔴 **(A) — ERRADA:** esqueceu que no 2º caso ela ganhou energia cinética inicial no lançamento.
- 🔴 **(C) e (D) — ERRADAS:** a gravidade $g$ não muda com a altura de queda!
</details>

---

### Q04 (CEDERJ 2026.2 — Q18) — Encontro entre MU e MUV
Em uma corrida em linha reta, um dos competidores está na metade do percurso (cujo comprimento total é $L$), quando o outro competidor dá sua largada. O primeiro competidor mantém sua velocidade constante igual a $v_1$ até o final do percurso, enquanto o segundo faz o percurso todo com aceleração constante $a_2$. Sabendo que eles cruzam a linha de chegada ao mesmo tempo, a aceleração do segundo corredor é dada por:
- **(A)** $a_2 = v_1^2/(8L)$
- **(B)** $a_2 = v_1^2/(4L)$
- **(C)** $a_2 = 4v_1^2/L$
- **(D)** $a_2 = 8v_1^2/L$

<details>
<summary>✅ Ver Gabarito Comentado</summary>

**Passo a passo:**
1. **1º corredor (MU):** falta metade do caminho ($L/2$) com velocidade $v_1$ → tempo $t = \dfrac{L/2}{v_1} = \dfrac{L}{2v_1}$.
2. **2º corredor (MUV saindo do repouso):** percorre $L$ inteiro no mesmo tempo $t$:
   $$L = \frac{a_2 t^2}{2} \Rightarrow a_2 = \frac{2L}{t^2} = \frac{2L}{\left(\frac{L}{2v_1}\right)^2} = \frac{2L}{\frac{L^2}{4v_1^2}} = \mathbf{\frac{8v_1^2}{L}}$$

- 🔵 **(D) $a_2 = 8v_1^2/L$ — CORRETA.**
- 🔴 **(A) e (B) — ERRADAS:** unidades invertidas! ($v^2/L$ tem unidade de aceleração $\frac{\text{m}^2/\text{s}^2}{\text{m}} = \text{m/s}^2$; o fator é 8 no numerador, não no denominador!).
- 🔴 **(C) — ERRADA:** esqueceu o denominador $2$ da fórmula $\frac{1}{2}a t^2$.
</details>

---

# 🧩 TEMA 2: DINÂMICA, LEIS DE NEWTON, MOVIMENTO CIRCULAR, TRABALHO E ESTÁTICA (5 questões)

## 🎓 Aula Dinâmica do Tema

### 1. As 3 Leis de Newton na Prática
- **1ª Lei (Inércia):** sem força resultante, o corpo fica parado ou em velocidade constante.
- **2ª Lei ($F_R = m \cdot a$):**
  - **Blocos ligados por fios:** todos andam juntos, logo têm a **mesma aceleração** ($a = \frac{F}{m_{\text{total}}}$). Se os blocos têm massas iguais, a força resultante em cada um é igual ($F_R = \frac{F}{n}$)!
  - **Elevador:** duas forças no passageiro — **Peso ($P$)** para baixo e **Normal ($N$)** para cima:
    - Acelerando para **cima** → força para cima vence → **$N > P$** (você se sente mais pesado!).
    - Velocidade **constante** → empate → **$N = P$**.
    - Freando subindo (ou acelerando descendo = aceleração para **baixo**) → força para baixo vence → **$N < P$** (frio na barriga!).
- **3ª Lei (Ação e Reação):** forças em pares de mesmo módulo, sentidos opostos, em corpos diferentes.

### 2. Movimento Circular Uniforme (Força Centrípeta)
$$F_c = \frac{m \cdot v^2}{R}$$
- Atenção ao **$v^2$**: se a velocidade dobra ($\times 2$), a força centrípeta multiplica por **$2^2 = 4$**! Se o raio cai pela metade ($\div 2$), a força multiplica por **$2$**!

### 3. Trabalho ($W$) e Potência ($P$)
- **Trabalho para erguer algo de massa $M$ a uma altura $h$:** $W = M \cdot g \cdot h$ *(NÃO depende da velocidade!)*.
- **Potência:** $P = \dfrac{W}{\Delta t} = F \cdot v$ *(quem faz o mesmo trabalho em menos tempo / mais rápido tem **MAIOR potência**!)*.

### 4. Estática — Equilíbrio de Gangorra (Torque / Momento)
Para uma prancha equilibrar perfeitamente na horizontal com forças iguais nas pontas, os torques em relação ao centro têm que se anular (em **lados opostos**!):
$$m_1 \cdot d_1 = m_2 \cdot d_2$$
*(Mais pesado fica mais perto do centro; mais leve fica mais longe!)*

---

## 📝 Questões Reais do Tema 2

### Q05 (CEDERJ 2025.2 — Q18) — Blocos Ligados (2ª Lei de Newton)
Três blocos idênticos de massa $m$, numerados 1, 2 e 3 da esquerda para a direita, estão conectados entre si por fios inextensíveis e de massas desprezíveis sobre uma mesa horizontal sem atrito. Uma força horizontal $\vec{F}$ para a direita é aplicada no bloco 3.
As forças resultantes $\vec{f}_1$ e $\vec{f}_2$ que atuam, respectivamente, nos blocos 1 e 2 são:
- **(A)** $\vec{f}_1 = \vec{f}_2 = \vec{F}$
- **(B)** $\vec{f}_1 = \vec{f}_2 = \frac{\vec{F}}{3}$
- **(C)** $\vec{f}_1 = \vec{f}_2 = \frac{2\vec{F}}{3}$
- **(D)** $\vec{f}_1 = \frac{\vec{F}}{3};\ \vec{f}_2 = \frac{2\vec{F}}{3}$

<details>
<summary>✅ Ver Gabarito Comentado</summary>

**Passo a passo:**
1. Os 3 blocos juntos têm massa $3m$, então $a = \dfrac{F}{3m}$.
2. A **força resultante** em cada bloco de massa $m$ é $f = m \cdot a = m \cdot \dfrac{F}{3m} = \mathbf{\dfrac{F}{3}}$ para TODOS os 3 blocos!

- 🔵 **(B) $\vec{f}_1 = \vec{f}_2 = \frac{\vec{F}}{3}$ — CORRETA.**
- 🔴 **(D) — ERRADA (a grande pegadinha!):** $\frac{F}{3}$ e $\frac{2F}{3}$ são as **TRAÇÕES nos fios**, não as forças resultantes em cada bloco!
- 🔴 **(A) e (C) — ERRADAS:** a soma das forças resultantes dos 3 blocos tem que dar $F$, não $3F$ nem $2F$.
</details>

---

### Q06 (CEDERJ 2026.1 — Q15) — Elevador (Normal e Peso)
Um estudante entra num elevador e aperta o botão para subir. Inicialmente o elevador acelera verticalmente para cima, até atingir uma certa velocidade (estágio I). Ele permanece com essa velocidade constante por um tempo (estágio II), até se aproximar do andar desejado, quando desacelera (estágio III) até parar.
$P$ representa o módulo da força gravitacional sobre o estudante e $N$ o módulo da força vertical que o elevador faz no estudante. As relações entre $P$ e $N$ nos estágios I e III são, respectivamente:
- **(A)** $P < N_I$ e $P < N_{III}$
- **(B)** $P < N_I$ e $P > N_{III}$
- **(C)** $P > N_I$ e $P < N_{III}$
- **(D)** $P > N_I$ e $P > N_{III}$

<details>
<summary>✅ Ver Gabarito Comentado</summary>

**Passo a passo:**
1. **Estágio I (acelera para cima):** força para cima ganha → $N_I > P$ (ou seja, $P < N_I$).
2. **Estágio III (sobe freando = aceleração para baixo):** força para baixo ganha → $P > N_{III}$.

- 🔵 **(B) $P < N_I$ e $P > N_{III}$ — CORRETA.**
- 🔴 **(A), (C), (D) — ERRADAS:** invertem o sentido da aceleração na arrancada ou na freada.
</details>

---

### Q07 (CEDERJ 2026.2 — Q13) — Movimento Circular Uniforme (Força Centrípeta)
Uma pequena esfera de massa $m$, presa à extremidade de um fio de massa desprezível, executa um movimento circular uniforme, com raio $R_0$, sobre uma mesa horizontal, sem atrito. Nessas condições, o módulo da velocidade da esfera é $v_0$ e a tração no fio é $T_0$. O fio é encurtado continuamente e, ao final desse processo, a esfera continua a executar um movimento circular uniforme, porém, com um raio $R_1 = R_0/2$, e o módulo da sua velocidade passa a ser $v_1 = 2v_0$. A razão entre a tensão final $T_1$ e $T_0$ é:
- **(A)** 1
- **(B)** 2
- **(C)** 4
- **(D)** 8

<details>
<summary>✅ Ver Gabarito Comentado</summary>

**Passo a passo (a tração É a força centrípeta!):**
$$T_0 = \frac{m v_0^2}{R_0} \qquad \Longrightarrow \qquad T_1 = \frac{m (2v_0)^2}{R_0/2} = \frac{4 m v_0^2}{R_0 / 2} = \mathbf{8} \cdot \frac{m v_0^2}{R_0} = 8 T_0$$

- 🔵 **(D) 8 — CORRETA.**
- 🔴 **(C) 4 — ERRADA:** esqueceu de dividir pelo $R_0/2$ (dividir por metade dobra o valor!).
- 🔴 **(B) 2 — ERRADA:** esqueceu de elevar a velocidade ao quadrado ($v^2$).
- 🔴 **(A) 1 — ERRADA:** achou que dobrar $v$ e dividir $R$ se cancelavam.
</details>

---

### Q08 (CEDERJ 2025.1 — Q14) — Trabalho e Potência
Um halterofilista ergue verticalmente um halter de massa $M$ por uma altura $A$ com uma velocidade constante $v_1$. Ele repete o mesmo procedimento, porém, com uma velocidade $v_2 > v_1$.
As relações entre os trabalhos $W_1$ e $W_2$ realizados pelo halterofilista sobre o halter e entre as potências $P_1$ e $P_2$ despendidas nos dois movimentos são, respectivamente:
- **(A)** $W_1 = W_2; P_1 = P_2$
- **(B)** $W_1 = W_2; P_1 < P_2$
- **(C)** $W_1 < W_2; P_1 < P_2$
- **(D)** $W_1 < W_2; P_1 = P_2$

<details>
<summary>✅ Ver Gabarito Comentado</summary>

**Passo a passo:**
1. **Trabalho:** mesma massa $M$, mesma altura $A$ → $W = M g A$ é **IGUAL** ($W_1 = W_2$).
2. **Potência:** $P = F \cdot v$. Como $v_2 > v_1$ (fez mais rápido), **$P_2 > P_1$** ($P_1 < P_2$).

- 🔵 **(B) $W_1 = W_2; P_1 < P_2$ — CORRETA.**
- 🔴 **(A) — ERRADA:** mais rápido exige mais potência!
- 🔴 **(C) e (D) — ERRADAS:** trabalho gravitacional depende só da altura e do peso, não da velocidade.
</details>

---

### Q09 (CEDERJ 2025.1 — Q18) — Estática (Torque / Equilíbrio)
Dois caixotes estão sobre uma prancha de massa desprezível. Um deles tem a massa igual a 36 kg e está apoiado a 1,0 m do centro da prancha. O outro, de massa igual a 30 kg, está a uma distância $D$ do centro da prancha. A prancha com os dois caixotes repousa horizontalmente, sustentada por dois trabalhadores que exercem forças verticais idênticas nas extremidades dela. O valor de $D$ e a disposição dos caixotes (se estão do mesmo lado ou em lados opostos em relação ao centro da prancha) são descritos, respectivamente, por:
- **(A)** $D = 1,2\text{ m}$ e em lados opostos.
- **(B)** $D = 1,2\text{ m}$ e do mesmo lado.
- **(C)** $D = 0,83\text{ m}$ e do mesmo lado.
- **(D)** $D = 0,83\text{ m}$ e em lados opostos.

<details>
<summary>✅ Ver Gabarito Comentado</summary>

**Passo a passo (regra da gangorra!):**
1. Para os 2 trabalhadores nas pontas fazerem **forças idênticas**, o centro de massa tem que ficar exatamente no **centro** da prancha → os caixotes precisam estar em **lados opostos**!
2. Equilíbrio de torques: $36 \times 1,0 = 30 \times D \Rightarrow D = \dfrac{36}{30} = \mathbf{1,2\text{ m}}$.

- 🔵 **(A) $D = 1,2\text{ m}$ e em lados opostos — CORRETA.**
- 🔴 **(B) e (C) — ERRADAS:** se estivessem do mesmo lado, o trabalhador daquele lado carregaria quase todo o peso!
- 🔴 **(D) — ERRADA:** inverteu a divisão ($30/36 = 0,83$); o caixote mais leve (30 kg) precisa ficar **mais longe** que 1,0 m para equilibrar o de 36 kg!
</details>

---

# 🧩 TEMA 3: HIDROSTÁTICA — EMPUXO, DENSIDADE E STEVIN (3 questões)

## 🎓 Aula Dinâmica do Tema

### 1. Empuxo e Peso Aparente
Quando você mergulha um objeto num líquido, a água empurra o objeto **para cima** com uma força chamada **Empuxo ($E$)**:
- **Peso aparente (o que o fio ou dinamômetro sente):** $P_{\text{ap}} = P - E$ (o fio fica mais "aliviado"!).
- **Ação e Reação na balança:** se a água empurra o objeto para cima com força $E$, o objeto empurra a água **para baixo** com a mesma força $E$ → a balança sob o copo **AUMENTA** em $+E$!
- **Relação mágica de densidades (objeto totalmente submerso):**
  $$\frac{\rho_{\text{objeto}}}{\rho_{\text{líquido}}} = \frac{P}{E}$$

### 2. Teorema de Stevin (Vasos Comunicantes)
$$P = P_{\text{atm}} + \rho \cdot g \cdot h$$
- **Regra de ouro:** dois pontos na **mesma linha horizontal** dentro do **mesmo líquido contínuo** têm **EXATAMENTE A MESMA PRESSÃO** ($P_A = P_B$)!
- Se em um lado há uma coluna de altura $h$ (densidade $\rho_1$) equilibrando uma coluna mais alta $H > h$ do outro líquido (densidade $\rho_2$):
  $$\rho_1 g h = \rho_2 g H \implies \text{coluna mais alta } (H > h) = \text{líquido MENOS denso } (\rho_2 < \rho_1)!$$

---

## 📝 Questões Reais do Tema 3

### Q10 (CEDERJ 2025.1 — Q16) — Empuxo, Tensão e Balança
Uma esfera de aço está em repouso, suspensa verticalmente por um fio e, nessa situação, o módulo da tensão no fio é $T$. Ao lado, uma cuba de vidro contendo água repousa sobre uma balança e observa-se que a leitura na balança é $L$. A esfera então é mergulhada verticalmente na cuba, mantida em equilíbrio pelo fio e totalmente submersa na água, sem tocar na cuba. Nessa situação, verifique o que ocorre com o módulo da tensão no fio e com a leitura na balança:
- **(A)** $T$ e $L$ diminuem.
- **(B)** $T$ e $L$ aumentam.
- **(C)** $T$ aumenta e $L$ diminui.
- **(D)** $T$ diminui e $L$ aumenta.

<details>
<summary>✅ Ver Gabarito Comentado</summary>

**Passo a passo:**
1. A água faz empuxo $E$ para cima na esfera → ajuda o fio a segurar → **$T$ diminui** ($T' = P - E$).
2. Por Ação e Reação, a esfera empurra a água para baixo com força $E$ → **$L$ aumenta** ($L' = L + E$).

- 🔵 **(D) $T$ diminui e $L$ aumenta — CORRETA.**
- 🔴 **(A), (B), (C) — ERRADAS:** violam o equilíbrio de forças ou a 3ª Lei de Newton.
</details>

---

### Q11 (CEDERJ 2026.2 — Q14) — Peso Aparente e Razão de Densidades
Um objeto é pendurado por um fio de massa desprezível em um dinamômetro que registra o peso do objeto igual a $P$. A seguir, esse objeto é mergulhado em uma piscina com água, ficando totalmente submerso sem tocar nas paredes ou no fundo da piscina. Nessas condições, em equilíbrio estático, observa-se que o dinamômetro passa a registrar um peso aparente igual a $0,95P$. A razão entre a densidade do objeto ($\rho_o$) e a densidade da água ($\rho_a$) é dada por:
- **(A)** 20
- **(B)** 15
- **(C)** 10
- **(D)** 5

<details>
<summary>✅ Ver Gabarito Comentado</summary>

**Passo a passo:**
1. $E = P - P_{\text{ap}} = P - 0,95P = 0,05P$.
2. Como está totalmente submerso ($V_{\text{sub}} = V_o$):
   $$\frac{\rho_o}{\rho_a} = \frac{P}{E} = \frac{P}{0,05P} = \frac{1}{0,05} = \frac{100}{5} = \mathbf{20}$$

- 🔵 **(A) 20 — CORRETA.**
- 🔴 **(B), (C), (D) — ERRADAS:** erros na divisão $1 / 0,05$.
</details>

---

### Q12 (CEDERJ 2026.1 — Q18) — Vasos Comunicantes (Teorema de Stevin)
Um recipiente de vidro em vasos comunicantes contém dois fluidos imiscíveis de densidades distintas ($\rho_1$ e $\rho_2$) em repouso. A interface entre os fluidos está à altura $h_i$ do fundo. Os pontos A e B estão ambos no fluido 1, na mesma altura $h_i$ do fundo: acima de A há uma coluna de fluido 1 de altura $h$; acima de B há uma coluna de fluido 2 de altura $H$, sendo $H > h$.
Sabendo-se que $H > h$, as relações entre as pressões $P_A$ e $P_B$ e entre as densidades $\rho_2$ e $\rho_1$ são, respectivamente:
- **(A)** $P_B > P_A$ e $\rho_2 > \rho_1$
- **(B)** $P_B < P_A$ e $\rho_2 < \rho_1$
- **(C)** $P_B = P_A$ e $\rho_2 > \rho_1$
- **(D)** $P_B = P_A$ e $\rho_2 < \rho_1$

<details>
<summary>✅ Ver Gabarito Comentado</summary>

**Passo a passo:**
1. A e B estão na mesma altura dentro do mesmo fluido 1 contínuo → **$P_B = P_A$**.
2. Logo $\rho_1 g h = \rho_2 g H$. Como $H > h$, para o produto dar igual, $\rho_2$ precisa ser **menor** → **$\rho_2 < \rho_1$** (também: o fluido 2 flutua em cima do 1, então é menos denso!).

- 🔵 **(D) $P_B = P_A$ e $\rho_2 < \rho_1$ — CORRETA.**
- 🔴 **(A) e (B) — ERRADAS:** em equilíbrio no mesmo nível do mesmo líquido, as pressões são iguais!
- 🔴 **(C) — ERRADA:** se $\rho_2$ fosse mais denso, precisaria de uma coluna MENOR, não maior (e afundaria!).
</details>

---

# 🧩 TEMA 4: CALORIMETRIA E TERMODINÂMICA (3 questões)

## 🎓 Aula Dinâmica do Tema

### 1. Calor Sensível ("Que Macete!")
$$Q = m \cdot c \cdot \Delta T$$
- $m$ = massa (ou litros de água, pois $1\text{ L} = 1\text{ kg}$!)
- $c$ = calor específico (quanto maior $c$, mais calor o material absorve/libera para variar a mesma temperatura!)
- $\Delta T = T_{\text{final}} - T_{\text{inicial}}$ (variação de temperatura — **atenção: subtraia as temperaturas!**)

### 2. 1ª Lei da Termodinâmica (Gases Ideais)
$$\Delta U = Q - W \quad \Longleftrightarrow \quad Q = \Delta U + W$$
Decorando os sinais em 10 segundos:
- **$\Delta U$ (Energia Interna)** depende **SÓ da Temperatura ($T$)**:
  - **Isotérmica** ($T$ constante) $\implies \mathbf{\Delta U = 0} \implies \mathbf{Q = W}$!
- **$W$ (Trabalho realizado pelo gás)** depende do **Volume ($V$)**:
  - **Expansão** ($V$ aumenta) $\implies W > 0$
  - **Compressão** ($V$ diminui) $\implies \mathbf{W < 0}$
- **$Q$ (Calor):** $Q > 0$ (absorve calor) | $Q < 0$ (libera/perde calor).

---

## 📝 Questões Reais do Tema 4

### Q13 (CEDERJ 2025.1 — Q17) — Calor Sensível ($Q = m c \Delta T$)
Dois blocos de massas idênticas, um de alumínio ($Al$) e outro de ferro ($Fe$), são aquecidos em um forno até atingirem a mesma temperatura. Eles são retirados e, separadamente, resfriam-se até atingir a temperatura ambiente. $Q_{Al}$ e $Q_{Fe}$ denotam as respectivas quantidades de calor que cada bloco liberou no seu processo de resfriamento. Considerando que o calor específico do alumínio é o dobro do calor específico do ferro, a razão $Q_{Al}/Q_{Fe}$ é:
- **(A)** $1/2$
- **(B)** $1$
- **(C)** $2$
- **(D)** $4$

<details>
<summary>✅ Ver Gabarito Comentado</summary>

**Passo a passo:**
- Mesma massa $m$, mesma variação de temperatura $\Delta T$, e $c_{Al} = 2 c_{Fe}$.
- $\dfrac{Q_{Al}}{Q_{Fe}} = \dfrac{m \cdot (2c_{Fe}) \cdot \Delta T}{m \cdot c_{Fe} \cdot \Delta T} = \mathbf{2}$.

- 🔵 **(C) 2 — CORRETA.**
- 🔴 **(A), (B), (D) — ERRADAS:** $Q$ é diretamente proporcional ao calor específico $c$.
</details>

---

### Q14 (CEDERJ 2025.2 — Q16) — Calor Sensível com Razão
$Q$ representa a quantidade de calor necessária para aquecer quatro litros de água, originalmente a $10\,^\circ\text{C}$, até que ela atinja $50\,^\circ\text{C}$. $Q_2$ denota a quantidade de calor para aquecer dois litros de água de $10\,^\circ\text{C}$ até $90\,^\circ\text{C}$.
A razão $\dfrac{Q_2}{Q}$ é:
- **(A)** $1$
- **(B)** $\frac{10}{9}$
- **(C)** $\frac{9}{10}$
- **(D)** $2$

<details>
<summary>✅ Ver Gabarito Comentado</summary>

**Passo a passo:**
1. $Q$: $m = 4\text{ L}$ e $\Delta T = 50 - 10 = 40\,^\circ\text{C}$ → $4 \times 40 = 160$.
2. $Q_2$: $m = 2\text{ L}$ e $\Delta T = 90 - 10 = 80\,^\circ\text{C}$ → $2 \times 80 = 160$.
3. $\dfrac{Q_2}{Q} = \dfrac{160}{160} = \mathbf{1}$.

- 🔵 **(A) 1 — CORRETA.**
- 🔴 **(B) e (C) — ERRADAS:** pegadinha de usar as temperaturas finais ($90$ e $50$) sem subtrair os $10\,^\circ\text{C}$ iniciais ($2\times 90 / 4\times 50 = 180/200 = 9/10$)!
- 🔴 **(D) 2 — ERRADA:** esqueceu que a massa caiu pela metade!
</details>

---

### Q15 (CEDERJ 2026.1 — Q14) — 1ª Lei da Termodinâmica (Compressão Isotérmica)
Na compressão isotérmica de um gás ideal, a quantidade de calor $Q$ absorvida pelo gás e o trabalho $W$ realizado por ele são, respectivamente:
- **(A)** $Q = 0$ e $W < 0$
- **(B)** $Q < 0$ e $W > 0$
- **(C)** $Q < 0$ e $W < 0$
- **(D)** $Q = 0$ e $W > 0$

<details>
<summary>✅ Ver Gabarito Comentado</summary>

**Passo a passo:**
1. **Isotérmica** → temperatura não muda → $\Delta U = 0$ → $Q = W$.
2. **Compressão** → volume diminui → trabalho realizado pelo gás é **negativo** ($W < 0$).
3. Como $Q = W$, então **$Q < 0$** também!

- 🔵 **(C) $Q < 0$ e $W < 0$ — CORRETA.**
- 🔴 **(A) e (D) — ERRADAS:** $Q = 0$ é transformação **adiabática**, não isotérmica!
- 🔴 **(B) — ERRADA:** $W > 0$ é expansão, não compressão.
</details>

---

# 🧩 TEMA 5: ELETRODINÂMICA — POTÊNCIA E CIRCUITOS (3 questões)

## 🎓 Aula Dinâmica do Tema

### 1. As 2 Fórmulas Mestras
$$U = R \cdot i \qquad \text{(Lei de Ohm)} \qquad \text{e} \qquad P = U \cdot i \qquad \text{(Potência)}$$
- **Aparelho Bivolt:** tem a **mesma potência $P$** tanto em 110 V quanto em 220 V. Como $P = U \cdot i$, se a tensão $U$ cai pela metade, a corrente $i$ **DOBRA**!

### 2. Associação de Resistores
- **Em SÉRIE (um atrás do outro):**
  - Mesma corrente $i$ passa por todos.
  - $R_{\text{eq}} = R_1 + R_2$.
  - A tensão $U$ se **divide** proporcionalmente à resistência ($U = R \cdot i$).
- **Em PARALELO (caminhos lado a lado):**
  - Mesma tensão $U$ nos dois ramos.
  - Para **2 resistores iguais $R$** em paralelo: **$R_{\text{eq}} = \dfrac{R}{2}$**!
- **Ponte de Wheatstone equilibrada (ddp = 0 entre os pontos médios de dois ramos paralelos):**
  $$\frac{r_1}{r_2} = \frac{r_3}{r_4} \quad \Longleftrightarrow \quad r_1 \cdot r_4 = r_2 \cdot r_3$$

---

## 📝 Questões Reais do Tema 5

### Q16 (CEDERJ 2025.2 — Q17) — Potência Elétrica (Aparelho Bivolt)
Um aparelho eletrônico bivolt, cuja potência é $P$, pode ser ligado tanto em uma rede de 110 V quanto em uma de 220 V sem prejudicar o seu funcionamento. As correntes elétricas que alimentam esse aparelho em cada um dos casos são representadas, respectivamente, por $I_{110}$ e $I_{220}$. A relação entre elas é:
- **(A)** $I_{110} = I_{220}$
- **(B)** $I_{110} = 2I_{220}$
- **(C)** $I_{110} = \frac{1}{2}I_{220}$
- **(D)** $I_{110} = 4I_{220}$

<details>
<summary>✅ Ver Gabarito Comentado</summary>

**Passo a passo:**
- $P = 110 \cdot I_{110} = 220 \cdot I_{220} \Rightarrow I_{110} = \dfrac{220}{110} I_{220} = \mathbf{2I_{220}}$.

- 🔵 **(B) $I_{110} = 2I_{220}$ — CORRETA.**
- 🔴 **(A), (C), (D) — ERRADAS:** tensão menor precisa de corrente **maior** (inversamente proporcionais para potência fixa).
</details>

---

### Q17 (CEDERJ 2026.1 — Q16) — Circuito Misto de Resistores
Três resistores idênticos de resistência $R$ estão ligados a uma bateria ideal: o resistor **A** está em série com o conjunto formado por **B** e **C** ligados em paralelo entre si.
A razão $V_A / V_B$ entre as voltagens nos terminais dos resistores A e B é dada por:
- **(A)** 2
- **(B)** 3/2
- **(C)** 2/3
- **(D)** 1/2

<details>
<summary>✅ Ver Gabarito Comentado</summary>

**Passo a passo (super rápido!):**
1. A corrente total $i$ passa inteira por **A** → $V_A = R \cdot i$.
2. Depois, a corrente $i$ se divide igualmente nos 2 ramos iguais (**B** e **C**) → passa $\frac{i}{2}$ em **B** → $V_B = R \cdot \frac{i}{2}$.
3. Razão: $\dfrac{V_A}{V_B} = \dfrac{R \cdot i}{R \cdot i/2} = \mathbf{2}$.
*(Ou: $R_{BC} = R/2$; como $R_A = R$ é o dobro de $R_{BC} = R/2$, $V_A$ é o dobro de $V_B$!)*

- 🔵 **(A) 2 — CORRETA.**
- 🔴 **(D) 1/2 — ERRADA:** inverteu para $V_B/V_A$.
- 🔴 **(B) e (C) — ERRADAS:** erros ao calcular a resistência equivalente em paralelo.
</details>

---

### Q18 (CEDERJ 2026.2 — Q15) — Ponte de Wheatstone (Circuito com 4 Resistores)
Quatro resistores $r_1, r_2, r_3$ e $r_4$ estão conectados a uma bateria ideal em dois ramos paralelos: ramo superior com $r_1$ e $r_2$ em série (ponto 1 entre eles) e ramo inferior com $r_3$ e $r_4$ em série (ponto 2 entre eles). Sabendo que $r_1 = 150\,\Omega$, $r_2 = 100\,\Omega$, $r_3 = 90\,\Omega$, o valor de $r_4$ para que a diferença de potencial entre os pontos (1) e (2) seja nula é:
- **(A)** $r_4 = 40\,\Omega$
- **(B)** $r_4 = 60\,\Omega$
- **(C)** $r_4 = 135\,\Omega$
- **(D)** $r_4 = 160\,\Omega$

<details>
<summary>✅ Ver Gabarito Comentado</summary>

**Passo a passo (ponte equilibrada!):**
$$\frac{r_1}{r_2} = \frac{r_3}{r_4} \implies \frac{150}{100} = \frac{90}{r_4} \implies 150 r_4 = 9000 \implies r_4 = \mathbf{60\,\Omega}$$

- 🔵 **(B) $r_4 = 60\,\Omega$ — CORRETA.**
- 🔴 **(C) $135\,\Omega$ — ERRADA:** montou a proporção invertida ($150/100 = r_4/90$).
- 🔴 **(A) e (D) — ERRADAS:** erros de conta.
</details>

---

# 🧩 TEMA 6: ELETROSTÁTICA E MAGNETISMO (4 questões)

## 🎓 Aula Dinâmica do Tema

### 1. Lei de Coulomb (Força entre Cargas)
$$F = \frac{k \cdot |q_1 \cdot q_2|}{d^2}$$
- **Sinais iguais** se repelem; **sinais opostos** se atraem.
- Atenção ao **$d^2$**: se a distância dobra ($2d$), a força cai **$4$ vezes** ($2^2 = 4$)! Para compensar e empatar a força, a carga mais distante precisa ser **$4$ vezes maior** e de **sinal oposto** (para puxar contra a outra)!

### 2. Soma Vetorial (Campo Elétrico e Bússola/Campo Magnético)
- **Simetria:** se 3 vetores iguais somam **ZERO** ($\vec{E}_1 + \vec{E}_2 + \vec{E}_3 = \vec{0}$), então a soma de **2 deles** ($\vec{E}_1 + \vec{E}_2$) tem que cancelar o 3º → logo tem **EXATAMENTE o mesmo tamanho** ($E$) que 1 vetor sozinho!
- **Vetores perpendiculares (90° — ex.: Norte e Leste):** formam um **triângulo retângulo**!
  - A resultante (hipotenusa) é **SEMPRE MAIOR** que cada cateto ($B_r > B_\parallel$)!
  - Se o ângulo com o Norte é pequeno ($15^\circ < 45^\circ$), o campo do Norte ($B_\parallel$) é **maior** que o campo do Leste ($b < B_\parallel$).

### 3. Campo Elétrico Uniforme e Potencial ($V$)
- **Regra imbatível:** andando **NO SENTIDO DA SETA** do campo elétrico $\vec{E}$, o potencial elétrico $V$ sempre **DIMINUI**!
- Andando **PERPENDICULAR** às linhas de campo (superfície equipotencial), o potencial é **IGUAL**!

---

## 📝 Questões Reais do Tema 6

### Q19 (CEDERJ 2025.2 — Q14) — Lei de Coulomb (Equilíbrio de Cargas)
Duas cargas elétricas pontuais $q_1$ e $q_2$ estão fixas e separadas por uma distância $d$. Uma terceira carga livre $q_3$ é abandonada sobre a reta que passa por $q_1$ e $q_2$ numa posição distando $d$ de $q_2$ e $2d$ de $q_1$.
A relação entre $q_1$ e $q_2$ para que $q_3$ permaneça em repouso depois de abandonada é:
- **(A)** $q_1 = 2q_2$
- **(B)** $q_1 = 4q_2$
- **(C)** $q_1 = -2q_2$
- **(D)** $q_1 = -4q_2$

<details>
<summary>✅ Ver Gabarito Comentado</summary>

**Passo a passo:**
1. Como $q_3$ está fora do segmento entre $q_1$ e $q_2$ (as duas ficam do mesmo lado dela), para uma puxar e a outra empurrar, **$q_1$ e $q_2$ precisam ter SINAIS OPOSTOS** (elimina A e B!).
2. Igualando os módulos das forças: $\dfrac{k|q_1 q_3|}{(2d)^2} = \dfrac{k|q_2 q_3|}{d^2} \Rightarrow \dfrac{|q_1|}{4} = |q_2| \Rightarrow |q_1| = 4|q_2|$.
3. Com sinal oposto: **$q_1 = -4q_2$**.

- 🔵 **(D) $q_1 = -4q_2$ — CORRETA.**
- 🔴 **(A) e (C) — ERRADAS:** esqueceram de elevar a distância $2d$ ao quadrado!
- 🔴 **(B) — ERRADA:** esqueceu que precisam ter sinais opostos.
</details>

---

### Q20 (CEDERJ 2025.1 — Q15) — Campo Elétrico Resultante (Simetria)
Quando uma carga $q$ é posta num vértice de um triângulo equilátero, o campo elétrico no centro do triângulo tem intensidade $E$. Quando três cargas idênticas $q$ são colocadas uma em cada vértice do triângulo, o campo elétrico resultante no centro do triângulo é nulo.
Quando uma carga $q$ é posta num vértice, outra carga idêntica $q$ é colocada em outro vértice, enquanto o terceiro vértice do triângulo permanece vazio, o campo elétrico no centro do triângulo tem intensidade $E'$. A razão $E'/E$ é igual a:
- **(A)** 1
- **(B)** 2
- **(C)** 3
- **(D)** 2/3

<details>
<summary>✅ Ver Gabarito Comentado</summary>

**Passo a passo (o truque da simetria — zero conta!):**
- Com 3 cargas: $\vec{E}_1 + \vec{E}_2 + \vec{E}_3 = \vec{0}$.
- Portanto, a soma de apenas 2 cargas é $\vec{E}' = \vec{E}_1 + \vec{E}_2 = -\vec{E}_3$.
- O módulo de $-\vec{E}_3$ é exatamente **$E$**! Logo $E'/E = \mathbf{1}$.

- 🔵 **(A) 1 — CORRETA.**
- 🔴 **(B) 2 — ERRADA:** pegadinha de somar os módulos $E + E = 2E$ sem considerar que são vetores a $120^\circ$!
- 🔴 **(C) e (D) — ERRADAS:** não respeitam a soma vetorial.
</details>

---

### Q21 (CEDERJ 2026.2 — Q16) — Campo Elétrico Uniforme e Potencial
Numa região com campo elétrico uniforme $\vec{E}$ vertical apontando para **cima**: o ponto (1) está mais abaixo; o ponto (2) está mais acima (na direção da seta do campo); e o ponto (3) está na mesma linha horizontal que (2), perpendicular às linhas de campo.
A relação entre os potenciais elétricos $V_1$, $V_2$ e $V_3$ é:
- **(A)** $V_1 > V_2 = V_3$
- **(B)** $V_1 < V_2 = V_3$
- **(C)** $V_1 > V_2 > V_3$
- **(D)** $V_1 < V_2 < V_3$

<details>
<summary>✅ Ver Gabarito Comentado</summary>

**Passo a passo:**
1. (2) e (3) estão numa linha **perpendicular** ao campo (equipotencial) → **$V_2 = V_3$**.
2. Seguindo a seta do campo (de baixo para cima, de 1 para 2), o potencial **diminui** → **$V_1 > V_2$**.
3. Juntando: **$V_1 > V_2 = V_3$**.

- 🔵 **(A) $V_1 > V_2 = V_3$ — CORRETA.**
- 🔴 **(B) — ERRADA:** inverteu a regra (achou que o potencial cresce na direção do campo).
- 🔴 **(C) e (D) — ERRADAS:** esqueceram que pontos na perpendicular têm o mesmo potencial.
</details>

---

### Q22 (CEDERJ 2025.2 — Q15) — Magnetismo e Bússola (Vetores a 90°)
Em uma dada região, a componente do campo magnético da Terra na direção paralela à sua superfície é $B_\parallel$ (apontando para o Norte). Um ímã é aproximado da bússola, aplicando um campo magnético adicional de intensidade $b$ na direção Leste-Oeste, fazendo com que a agulha dê um giro de $15^\circ$ em relação ao Norte. Sendo $B_r$ o campo magnético resultante na agulha, as relações entre $b$ e $B_\parallel$ e entre $B_r$ e $B_\parallel$ são:
- **(A)** $b > B_\parallel$ e $B_r > B_\parallel$
- **(B)** $b > B_\parallel$ e $B_r < B_\parallel$
- **(C)** $b < B_\parallel$ e $B_r > B_\parallel$
- **(D)** $b < B_\parallel$ e $B_r < B_\parallel$

<details>
<summary>✅ Ver Gabarito Comentado</summary>

**Passo a passo:**
1. $B_\parallel$ (Norte) e $b$ (Leste-Oeste) são **perpendiculares** ($90^\circ$) → $B_r = \sqrt{B_\parallel^2 + b^2}$ (hipotenusa!), logo **$B_r > B_\parallel$** sempre!
2. A agulha virou só $15^\circ$ (bem perto do Norte, longe de $45^\circ$) → o campo da Terra ($B_\parallel$) é mais forte que o do ímã ($b$) → **$b < B_\parallel$** (pois $\operatorname{tg} 15^\circ = b / B_\parallel < 1$).

- 🔵 **(C) $b < B_\parallel$ e $B_r > B_\parallel$ — CORRETA.**
- 🔴 **(A) e (B) — ERRADAS:** se $b > B_\parallel$, o giro seria maior que $45^\circ$.
- 🔴 **(D) — ERRADA:** a hipotenusa de um triângulo retângulo nunca é menor que um cateto!
</details>

---

# 🧩 TEMA 7: ONDULATÓRIA, ACÚSTICA E ÓPTICA (2 questões — ZERO CONTA!)

## 🎓 Aula Dinâmica do Tema

### A Única Equação das Ondas Que Você Precisa:
$$v = \lambda \cdot f$$
- **$v$ = velocidade da onda** → depende **SÓ DO MEIO** onde a onda viaja!
  - Duas ondas de som no mesmo ar têm a **MESMA velocidade** ($v_1 = v_6$)!
  - Na luz passando de um meio para outro (refração): $v = \dfrac{c}{n}$ → onde o índice de refração $n$ é **MENOR**, a luz anda **MAIS RÁPIDO** ($v$ maior)!
- **$f$ = frequência** → depende **SÓ DA FONTE**!
  - Na **refração** (mudar de meio), a **frequência NUNCA MUDA**!
  - No **som:** som **AGUDO** = **alta frequência** ($f$ maior); som **GRAVE** = **baixa frequência** ($f$ menor).
- **$\lambda$ = comprimento de onda:**
  - Se $v$ é igual (mesmo meio): maior $f$ $\implies$ **menor $\lambda$**!
  - Se $f$ é igual (refração): maior $v$ $\implies$ **maior $\lambda$**!

---

## 📝 Questões Reais do Tema 7

### Q23 (CEDERJ 2026.2 — Q17) — Acústica (Som Agudo × Grave no Violão)
A primeira corda de um violão (mais fina) emite um som mais agudo (duas oitavas acima) que a sexta corda (mais grossa). Considere $\lambda_1, f_1, v_1$ para a onda sonora da corda 1 e $\lambda_6, f_6, v_6$ para a corda 6. As relações entre essas grandezas são:
- **(A)** $\lambda_1 = \lambda_6;\; f_1 > f_6;\; v_1 > v_6$
- **(B)** $\lambda_1 < \lambda_6;\; f_1 = f_6;\; v_1 < v_6$
- **(C)** $\lambda_1 < \lambda_6;\; f_1 > f_6;\; v_1 = v_6$
- **(D)** $\lambda_1 > \lambda_6;\; f_1 < f_6;\; v_1 = v_6$

<details>
<summary>✅ Ver Gabarito Comentado</summary>

**Passo a passo:**
1. As duas ondas sonoras viajam no **mesmo ar** → **$v_1 = v_6$**.
2. Som da corda 1 é mais **agudo** → maior frequência (**$f_1 > f_6$**).
3. Como $v = \lambda \cdot f$ é igual, quem tem maior $f$ tem **menor $\lambda$** (**$\lambda_1 < \lambda_6$**).

- 🔵 **(C) $\lambda_1 < \lambda_6;\; f_1 > f_6;\; v_1 = v_6$ — CORRETA.**
- 🔴 **(A) e (B) — ERRADAS:** mudam a velocidade do som no mesmo meio!
- 🔴 **(D) — ERRADA:** inverteu agudo com grave (achou que agudo tinha menor frequência).
</details>

---

### Q24 (CEDERJ 2026.1 — Q17) — Óptica (Refração da Luz)
Quando um feixe de luz laser, verde por exemplo, atravessa a interface entre dois meios, ele é desviado. Observa-se que o ângulo que o feixe de luz faz com a direção normal à interface é maior no meio que tem índice de refração menor. A comparação entre os módulos das velocidades, entre os respectivos comprimentos de onda e entre as frequências da luz nos dois meios é caracterizada por:
- **(A)** A frequência da luz é a mesma nos dois meios. A velocidade da luz no meio com menor índice de refração é maior e o seu comprimento de onda nesse meio também é maior.
- **(B)** A frequência da luz é a mesma nos dois meios. A velocidade da luz no meio com menor índice de refração é menor e o seu comprimento de onda nesse meio também é menor.
- **(C)** A frequência da luz no meio com menor índice de refração é menor. A velocidade das ondas é a mesma nos dois meios e a onda com frequência menor tem um comprimento de onda também menor.
- **(D)** A frequência da luz no meio com menor índice de refração é maior. A velocidade das ondas é a mesma nos dois meios e a onda com frequência maior tem um comprimento de onda menor.

<details>
<summary>✅ Ver Gabarito Comentado</summary>

**Passo a passo:**
1. Na refração, a **frequência NUNCA muda** → já elimina (C) e (D) na hora!
2. Menor índice de refração $n$ = menos "trânsito" para a luz → **maior velocidade $v$** → como $v = \lambda f$, também tem **maior $\lambda$**!

- 🔵 **(A) — CORRETA.**
- 🔴 **(B) — ERRADA:** inverteu o efeito do índice de refração (menor $n$ significa maior velocidade, não menor!).
- 🔴 **(C) e (D) — ERRADAS:** dizem que a frequência muda na refração (falso!).
</details>
