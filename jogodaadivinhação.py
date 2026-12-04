# Trabalho de introdução a programação
# Parte3

import random


def ler_numero(mensagem):
    # Fica pedindo até o jogador digitar um número inteiro válido
    while True:
        texto = input(mensagem).strip()
        if texto.lstrip("-").isdigit():
            return int(texto)
        print("Isso não é um número válido, tente de novo.")


def jogar():

    # Boa vindas ao jogo de adivinhação
    print("********************************")
    print("Bem vindo ao jogo de Adivinhação")
    print("********************************")

    # geração de numero aleatório entre 1 e 50
    numerosecreto = random.randrange(1, 51)
    totaldetentativas = 0
    pontos = 1000

    print("Qual nível de dificuldade você deseja?")
    print("(1) Fácil (2) Médio (3) Difícil (4) Sair")

    while totaldetentativas == 0:
        try:
            nivel = ler_numero("Defina o nível: ")
        except EOFError:
            return

        if nivel == 1:
            totaldetentativas = 20
        elif nivel == 2:
            totaldetentativas = 10
        elif nivel == 3:
            totaldetentativas = 5
        elif nivel == 4:
            return  # volta para o menu
        else:
            print("Nível inválido! Escolha 1, 2, 3 ou 4.")

    acertou = False

    while totaldetentativas > 0:
        print("Você tem ", totaldetentativas, " tentativas")

        try:
            chuteNumerico = ler_numero("Digite um número entre 1 e 50: ")
        except EOFError:
            print("Entrada encerrada. Fim do jogo.")
            return

        print("Você digitou: ", chuteNumerico)

        if chuteNumerico < 1 or chuteNumerico > 50:
            print("Você deve digitar um número entre 1 e 50!")
            continue  # não gasta tentativa

        acertou = chuteNumerico == numerosecreto
        maior = chuteNumerico > numerosecreto
        menor = chuteNumerico < numerosecreto

        # se voce digitar qualquer numero vou verificar se acertou ou errou
        if acertou:
            print(f"Parabéns! Você acertou e fez um total de {pontos} pontos!")
            break
        elif maior:
            print("Você errou! O seu chute foi maior que o número secreto.")
        elif menor:
            print("Você errou! O seu chute foi menor que o número secreto.")

        totaldetentativas = totaldetentativas - 1
        pontos_perdidos = abs(numerosecreto - chuteNumerico)
        pontos = pontos - pontos_perdidos

    if not acertou:
        print(f"Suas tentativas acabaram! O número secreto era {numerosecreto}.")

    print("Fim do jogo")


if __name__ == "__main__":
    jogar()
