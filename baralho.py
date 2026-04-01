import random
from rich import print


class Carta:
    """ Aqui será criado o molde de cada carta do baralho. Recebendo de atributos: Naipe, Nome, Valor."""
    def __init__(self, naipe , nome, valor):
        self.naipe = naipe
        self.nome = nome
        self.valor = valor

    def __str__(self):
        """Formatação da string"""
        return f'{self.nome} de {self.naipe} sua carta vale: {self.valor}'

class Baralho:
    """ Classe que representa o baralho. Recendo de atributos: Lista que armazenará as cartas e a chamada para a função
    construir onde será relacionado cada carta ao seu valor, nome e naipe. """
    def __init__(self):
        self.cartas = [] #lista para armazenar as 52 cartas
        self.construir() # chamando a função para construir as cartas

    def construir(self):
        """Função que relaciona cada naipe com o nome e o valor da carta. """
        naipes = ['Copas','Ouro','Pau','Espadas']
        valores = {'2': 2 , '3': 3 ,'4': 4,'5': 5,'6': 6, '7': 7, '8': 8, '9': 9, '10': 10,'J': 10, 'Q': 10, 'K': 10, 'A': 11}
        for naipe in naipes:
            for nome, valor in valores.items():
                nova_carta = Carta(naipe, nome, valor)
                self.cartas.append(nova_carta)

    def embaralhar (self):
        """o random shuffle embaralha a lista de cartas"""
        random.shuffle(self.cartas)

    def puxar_cartas (self):
        """retira a ultima carta embaralha do baralho"""
        return self.cartas.pop()