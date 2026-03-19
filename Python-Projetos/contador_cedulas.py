def caixa_eletronico():
    # Passo 01 - Definir as cédulas disponíveis
    cedulas = [100, 50, 20, 10, 5, 2]

    try:
        # Passo 02 - Solicitar o valor do saque
        valor = int(input("Digite o valor do saque: "))

        # Passo 03 - Validar o valor inserido
        if valor <= 0:
            print("Erro: O valor deve ser positivo.")
        elif valor % 2 != 0:
            print("Erro: O valor deve ser múltiplo de 2.")
        else:
            print("Cédulas entregues:")
            
            # Passo 04 - Calcular a quantidade de cédulas necessárias
            for cedula in cedulas:
                quantidade = valor // cedula  # Calcula quantas cédulas daquele valor podem ser entregues
                if quantidade > 0:
                    print(f"{quantidade} cédulas de R$ {cedula}")
                    valor = valor % cedula  # Atualiza o valor restante após entregar as cédulas

    # Passo 05 - Tratar erros de entradas inválidas
    except ValueError:
        print("Erro: Digite um valor numérico válido.")

caixa_eletronico()