from baralho import Baralho
from jogador import Mao, Fichas
from rich import print


class Jogo:
    """está sendo executado o jogo. O coração do código , onde cada função está em seu devido lugar."""
    def __init__(self):
        #PREPARÇÃO DA MESA PARA O JOGO
        self.baralho = Baralho()
        self.baralho.embaralhar()
        #CRIAÇÃO DOS DOIS JOGADORES
        self.jogador = Mao()
        self.dealer = Mao()
        self.ficha_jogador = Fichas()

    def nova_rodada(self):
        """Responsável por fazer a nova rodada"""
        self.baralho = Baralho()
        self.baralho.embaralhar()
        self.jogador = Mao()
        self.dealer = Mao()

    def distribuir_iniciais(self):
        """Distribuir 2 cartas para o Jogador e o Dealer"""
        for i in range(2):
            self.jogador.add_cartas(self.baralho.puxar_cartas())
            self.dealer.add_cartas(self.baralho.puxar_cartas())

# Função para exibir as cartas na mesa.
    def mostrar_mao(self,esconder_carta=True):  #Default Parameter. Equanto for True a segunda carta do Dealer permanecerá escondida.
        print('+='*30)
        print('-- CARTAS DO DEALER --')
        if esconder_carta:
            print(f'{self.dealer.cartas[0]}')
            print('[CARTA OCULTA]')
        else:
            for carta in self.dealer.cartas:
                print(f'{carta}')
            print(f'A PONTUAÇÃO DO DEALER É {self.dealer.pontos}')
        print('-- CARTAS DO JOGADOR --')
        for carta in self.jogador.cartas:
            print(f'{carta}')
        print(f'SUA PONTUAÇÃO TOTAL É {self.jogador.pontos}')
        print('+='*30 + '\n')

    def turno_jogador(self):
        """Onde o jogador decide se ele compra ou para.Enquanto ele não bater 21 ou estourar."""
        while self.jogador.pontos < 21:
            escolha = input ('Você quer [C]omprar ou [P]arar ? ').upper().strip()[0]
            if escolha == 'C':
                nova_carta = self.baralho.puxar_cartas()
                self.jogador.add_cartas(nova_carta)
                print(f'\n>>> Você comprou {nova_carta}')
                self.mostrar_mao() #PARA MOSTRAR A MESA ATUAL
            elif escolha == 'P':
                print('Você escolheu Parar.')
                break
            else:
                print("Opção inválida! Digite 'C' para Comprar ou 'P' para Parar.")

    def turno_dealer(self):
        """Lógica oficial: Dealer compra até ter 17 ou mais."""
        print("\n--- TURNO DO DEALER ---")
        self.mostrar_mao(esconder_carta=False)

        while self.dealer.pontos < 17:
            nova_carta = self.baralho.puxar_cartas()
            self.dealer.add_cartas(nova_carta)
            print(f">>> O Dealer comprou: {nova_carta}")
            self.mostrar_mao(esconder_carta=False)

        if self.dealer.pontos > 21:
            print('[green]O Dealer estourou! Você Ganhou![/]')
            self.ficha_jogador.resultado(True)
        elif self.dealer.pontos > self.jogador.pontos:
            print('[red]O Dealer Ganhou! Boa Sorte na Próxima![/]')
            self.ficha_jogador.resultado(False)
        elif self.dealer.pontos < self.jogador.pontos:
            print('[green]Você Ganhou!![/]')
            self.ficha_jogador.resultado(True)
        else:
            print('[yellow]Empate! O valor da aposta foi devolvido.[/]')
        print(f'Saldo final da partida: {self.ficha_jogador.total}')

    def iniciar_partida(self):
        """A primeira função a ser chamada e onde será chamada as demais funções do jogo ."""
        print("♠️ ♥️ BEM-VINDO AO BLACKJACK! ♣️ ♦️")
        print(f'O seu saldo é de: {self.ficha_jogador}')
        while True:
            try:
                valor = int(input("Qual o valor da sua aposta? "))
                if valor > 0 and valor <= self.ficha_jogador.total:
                    self.ficha_jogador.aposta = valor
                    break  # Aposta válida, sai do laço!
                else:
                    print("Valor inválido ou saldo insuficiente.")
            except ValueError:  #caso não seja digitado um número inteiro e ser identificado alguma letra/palavra.
                print("Por favor, digite apenas números inteiros.")
        print(f"\nAposta de {self.ficha_jogador.aposta} registrada! Distribuindo cartas...\n")
        self.distribuir_iniciais()
        self.mostrar_mao(esconder_carta=True)
        self.turno_jogador()
        if self.jogador.pontos > 21:
            print('[red]💥 ESTOUROU! Você passou de 21. O Dealer venceu.[/red]')
            # O JOGADOR PERDEU: Entregamos False para a sua função Resultado
            self.ficha_jogador.resultado(False)
        else:
            self.turno_dealer()



