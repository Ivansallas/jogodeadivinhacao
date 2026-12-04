import os
import random
from desenhojogo import desenhar_forca, mensagem_vencedor, mensagem_perdedor

# Número máximo de erros: é o número de partes do boneco no desenho
MAX_ERROS = 7


def carregar_palavras():
    # Procura o palavras.txt na mesma pasta deste arquivo,
    # assim o jogo funciona mesmo se for aberto de outra pasta
    pasta = os.path.dirname(os.path.abspath(__file__))
    caminho = os.path.join(pasta, "palavras.txt")

    palavras = []
    with open(caminho, "r", encoding="utf-8") as arquivo:
        for linha in arquivo:
            palavra = linha.strip().upper()
            if palavra:  # ignora linhas vazias
                palavras.append(palavra)
    return palavras


def jogar():
    # Jogo da forca
    print("********************************")
    print("Bem vindo ao jogo da Forca")
    print("********************************")

    # Lendo arquivo de palavras
    palavras = carregar_palavras()

    # Configurações do jogo
    palavrasecreta = random.choice(palavras)
    letrasacertadas = ["_"] * len(palavrasecreta)
    letraschutadas = []

    enforcou = False
    acertou = False
    tentativas = 0

    print("A palavra secreta tem {} letras".format(len(palavrasecreta)))
    print(" ".join(letrasacertadas))
    desenhar_forca(tentativas)

    # Loop principal do jogo
    while not enforcou and not acertou:
        try:
            chute = input("Digite uma letra: ")
        except EOFError:
            print("\nEntrada encerrada.")
            break
        chute = chute.strip().upper()

        # Validação: precisa ser exatamente uma letra
        if len(chute) != 1 or not chute.isalpha():
            print("Digite apenas UMA letra.")
            continue

        if chute in letraschutadas:
            print("Você já chutou a letra {}. Tente outra.".format(chute))
            continue
        letraschutadas.append(chute)

        if chute in palavrasecreta:
            index = 0
            for letra in palavrasecreta:
                if chute == letra:
                    letrasacertadas[index] = letra
                    print("Encontrei a letra {} na posição {}".format(letra, index))
                index = index + 1
        else:
            tentativas += 1
            print("Não tem a letra {} na palavra.".format(chute))
            desenhar_forca(tentativas)

        enforcou = tentativas == MAX_ERROS
        acertou = "_" not in letrasacertadas
        print("Palavra:", " ".join(letrasacertadas))
        print("Letras chutadas:", ", ".join(letraschutadas))
        print("Erros: {} de {}".format(tentativas, MAX_ERROS))

    # Verifica se o jogador ganhou ou perdeu
    if acertou:
        mensagem_vencedor()
    elif enforcou:
        mensagem_perdedor(palavrasecreta)

    print("Fim do jogo>>>>>>>>>>")


if __name__ == "__main__":
    jogar()
