# importação da biblioteca
import random

print("1 - facil")
print("2 - medio")
print("3 - dificil")
opcao = int(input("Digite a dificuldade desejada (1 a 3)"))

if opcao == 1:
    print("Selecionado facil 1")
    sorteio_max = 10
    tentativas_max = 3
elif opcao == 2:
    print("Selecionado medio 2")
    sorteio_max = 50
    tentativas_max = 5
elif opcao == 3:
    print("Selecionado dificil 3")
    sorteio_max = 100
    tentativas_max = 10

# Configurações do jogo
tentativas = 1
errou = True
numero = random.randint(0,sorteio_max)


while (tentativas <= tentativas_max):
    print("Tentativa:", tentativas)
    chute = int(input(f"Digite o seu chute (0 a {sorteio_max}):"))
    if chute == numero:
        print("Parabéns, você é o bonzao mesmo")
        errou = False
        break
    else:
        print("Errou :c")
        if numero>chute:
            print ("o numero sorteado é maior")
        else:
            print ("o numero sorteado é menor")
    tentativas = tentativas + 1
    
if errou == True:
    print("O numero sorteado era:", numero) # mostra p quem errou
print("### FIM DO JOGO ###")
