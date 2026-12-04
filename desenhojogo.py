def desenhar_forca(tentativas):
    # Cada erro acrescenta uma parte do boneco (de 0 a 7 erros)
    cabeca = "(_)" if tentativas >= 1 else "   "

    if tentativas >= 4:
        bracos = r"\|/"
    elif tentativas == 3:
        bracos = r"\| "
    elif tentativas == 2:
        bracos = r"\  "
    else:
        bracos = "   "

    corpo = " | " if tentativas >= 5 else "   "

    if tentativas >= 7:
        pernas = r"/ \ "
    elif tentativas == 6:
        pernas = "/   "
    else:
        pernas = "    "

    print("  _______     ")
    print(" |/      |    ")
    print(" |      {}   ".format(cabeca))
    print(" |      {}   ".format(bracos))
    print(" |      {}   ".format(corpo))
    print(" |      {}  ".format(pernas))
    print(" |            ")
    print("_|___         ")
    print()


def mensagem_perdedor(palavra_secreta):
    print("Puxa, você foi enforcado!")
    print("A palavra era {}".format(palavra_secreta))
    print("    _______________         ")
    print(r"   /               \       ")
    print(r"  /                 \      ")
    print(r"//                   \/\  ")
    print(r"\|   XXXX     XXXX   | /   ")
    print(" |   XXXX     XXXX   |/     ")
    print(" |   XXX       XXX   |      ")
    print(r" |                   |      ")
    print(r" \__      XXX      __/     ")
    print(r"   |\     XXX     /|       ")
    print("   | |           | |        ")
    print("   | I I I I I I I |        ")
    print("   |  I I I I I I  |        ")
    print(r"   \_             _/       ")
    print(r"     \_         _/         ")
    print(r"       \_______/           ")


def mensagem_vencedor():
    print("Parabéns, você ganhou!")
    print("       ___________      ")
    print("      '._==_==_=_.'     ")
    print("      .-\\:      /-.    ")
    print("     | (|:.     |) |    ")
    print("      '-|:.     |-'     ")
    print("        \\::.    /      ")
    print("         '::. .'        ")
    print("           ) (          ")
    print("         _.' '._        ")
    print("        '-------'       ")
