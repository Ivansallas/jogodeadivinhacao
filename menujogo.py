def escolherjogo():
    while True:
        print("──────▄▌▐▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▌")
        print("───▄▄██▌█░░░░ MENU  ░░░░▌.")
        print("▄▄▄▌▐██▌█░░░░  DE   ░░░░▌.")
        print("███████▌█▄▄▄▄ Jogo  ▄▄▄▄▌")
        print("▀❍▀▀▀▀▀▀▀▀❍❍▀▀▀▀▀▀❍❍▀")
        print("Escolha o jogo que deseja jogar:")
        print("[1] - Jogo da Forca")
        print("[2] - Jogo de Adivinhação")
        print("[3] - Sair")

        try:
            jogo = input("Qual jogo você deseja jogar? ").strip()
        except EOFError:
            print("\nAté a próxima!")
            return

        match jogo:
            case "1":
                import jogodaforca

                print("Jogando Jogo da Forca")
                jogodaforca.jogar()
            case "2":
                import jogodaadivinhação

                print("Jogando Jogo de Adivinhação")
                jogodaadivinhação.jogar()
            case "3":
                print("Até a próxima!")
                return
            case _:
                print("Opção inválida! Digite 1, 2 ou 3.")

        print()  # linha em branco antes de mostrar o menu de novo


if __name__ == "__main__":
    escolherjogo()
