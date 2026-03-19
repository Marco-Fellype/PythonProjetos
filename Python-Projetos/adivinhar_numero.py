import random
 
def adivinhar_numero():
    # Passo 01 - Gerar o número aleatório
    numero_secreto = random.randint(1, 100)
    tentativas = 0
 
    # Passo 02 - Criar o loop para interação
    while True:
        try:
            # Passo 03 - Capturar a entrada do usuário e validar o valor
            palpite = int(input("Tente adivinhar o número (1-100): "))
 
            # Se o número não estiver no intervalo de 1 a 100, lança uma exceção ValueError
            if not 1 <= palpite <= 100:
                raise ValueError("Número fora do intervalo! Digite um número entre 1 e 100.")
 
            tentativas += 1
 
            # Passo 04 - Comparar o palpite com o número secreto
            if palpite < numero_secreto:
                print("Muito baixo! Tente novamente.")
            elif palpite > numero_secreto:
                print("Muito alto! Tente novamente.")
            else:
                print(f"Parabéns! Você acertou o número {numero_secreto} em {tentativas} tentativas.")
                break
 
        # Passo 05 - Exibir e tratar mensagens de erro
        except ValueError as e:
            print(f"Entrada inválida: {e}")
 
adivinhar_numero()