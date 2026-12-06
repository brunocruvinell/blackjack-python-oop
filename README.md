# 🃏 Blackjack (21) em Python

Simulador de Blackjack jogado no terminal, feito para praticar Programação Orientada a Objetos, manipulação de listas e lógica de jogos.

## Como jogar

O objetivo é chegar o mais perto possível de **21 pontos** sem passar disso.

1. Você começa com **1000 fichas** e define o valor da aposta.
2. Você e o Dealer recebem duas cartas; uma carta do Dealer fica oculta.
3. Você escolhe **Comprar** (pedir mais uma carta) ou **Parar** (manter a mão atual).
4. O Dealer compra cartas até somar pelo menos 17 pontos.
5. J, Q e K valem 10. O Ás vale 11 ou 1, o que for melhor para a mão.

Ganhando, você recebe o valor apostado; perdendo, perde a aposta; no empate, a aposta é devolvida. O jogo acaba quando você decide parar ou fica sem fichas.

## Funcionalidades

- Baralho embaralhado a cada rodada
- Ajuste automático do valor do Ás (11 ou 1)
- Sistema de fichas e apostas
- Saída colorida no terminal com a biblioteca `rich`

## Estrutura

| Arquivo | Responsabilidade |
| :-- | :-- |
| `main.py` | Laço principal: inicia partidas e pergunta se o jogador quer continuar |
| `jogo.py` | Classe `Jogo`: distribui cartas, controla os turnos e decide o vencedor |
| `baralho.py` | Classes do baralho e das cartas |
| `jogador.py` | Classes `Mao` (cartas e pontuação) e `Fichas` (saldo e aposta) |

## Como executar

**Pré-requisito:** Python 3 instalado.

1. Clone o repositório e entre na pasta:

   ```bash
   git clone https://github.com/brunocruvinell/blackjack-python-oop.git
   cd blackjack-python-oop
   ```

2. Instale a dependência:

   ```bash
   pip install -r requirements.txt
   ```

3. Execute o jogo:

   ```bash
   python main.py
   ```
