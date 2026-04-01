from rich import print


class Mao:
    """
    Classe que representa as cartas que estará nas mãos do Dealer e do Jogador.
    Recebendo como Atributos uma lista que armazena as cartas nas mãos dos participantes da mesa.

    """
    def __init__(self,):
      self.cartas = []
      self.pontos = 0
      self.ases = 0

    def add_cartas(self, carta):
        """Necessário para quando o delaer ou o jogador necessita comprar carta."""
        self.cartas.append(carta)
        self.pontos += carta.valor
        if carta.nome == 'A':
            self.ases += 1
        self.ajustar_por_as()

    def ajustar_por_as(self):
        """Ajusta os pontos de acordo com a quantidade de pontos e ÁS que o jogador possui.Podendo valer 11 ou 1."""
        while self.pontos > 21 and self.ases > 0:
            self.pontos -= 10
            self.ases -= 1

class Fichas:
    """Fornece 1000 de créditos iniciais , podendo perder ou ganhar mais 'fichas' ao longo do jogo."""
    def __init__(self, saldo_inicial = 1000):
        self.total = saldo_inicial
        self.aposta = 0


    def resultado (self,ganhou):
        """Caso ganho seja Verdadeiro o jogador ganha o valor da aposta ,caso ganho seja Falso ele perde a aposta."""
        if ganhou == True:
            self.total += self.aposta
        else:
            self.total -= self.aposta

    def __str__(self):
        """Formatação"""
        return str(self.total)




