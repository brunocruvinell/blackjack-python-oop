from jogo import Jogo
from rich import print
#Criar o objeto
minha_mesa = Jogo()
#Inicia-se um loop até o jogador decidir parar.
while True:

     minha_mesa.iniciar_partida()

     if minha_mesa.ficha_jogador.total <= 0:
         print("\n💸 Você perdeu todas as suas fichas! O cassino venceu.")
         break
     print("-" * 30)
     jogarnovamente = input("Quer jogar mais uma rodada? [S/N]: ").upper().strip()

     if jogarnovamente == 'S':
         print("\nLimpando a mesa e embaralhando as cartas...\n")
         minha_mesa.nova_rodada()
     else:
         print(f"\nObrigado por jogar! Você saiu com {minha_mesa.ficha_jogador.total} fichas.")
         break