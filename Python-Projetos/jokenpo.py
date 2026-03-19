import random  # Importa a biblioteca 'random' para gerar escolhas aleatórias

def pedra_papel_tesoura():
    opcoes = ["pedra", "papel", "tesoura"]  # Define as opções do jogo

    escolha_computador = random.choice(opcoes)  # Computador escolhe aleatoriamente
    escolha_usuario = input("Escolha: pedra, papel ou tesoura? ").lower()  # Usuário faz sua escolha e converte para minúsculas

    if escolha_usuario not in opcoes:  # Verifica se a escolha do usuário é válida
        print("Escolha inválida!")
        return  # Encerra a função se a escolha for inválida

    print(f"Computador escolheu: {escolha_computador}")  # Mostra a escolha do computador

    if escolha_usuario == escolha_computador:  # Compara a escolha do usuário com a do computador
        print("Empate!")
    elif (  # Define as condições de vitória do usuário
        (escolha_usuario == "pedra" and escolha_computador == "tesoura") or
        (escolha_usuario == "papel" and escolha_computador == "pedra") or
        (escolha_usuario == "tesoura" and escolha_computador == "papel")
    ):
        print("Você venceu!")
    else:
        print("Você perdeu!")  # Se não houve empate e o usuário não ganhou, ele perdeu

pedra_papel_tesoura()  # Chama a função para executar o jogo