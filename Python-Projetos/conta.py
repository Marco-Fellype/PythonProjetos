# Passo 01: Receber os dados de entrada
valor_conta = float(input("Digite o valor da conta: "))  # Solicita o valor da conta e converte para float
porcentagem_gorjeta = float(input("Digite a porcentagem de gorjeta: "))  # Solicita a porcentagem da gorjeta e converte para float

# Passo 02: Calcular o valor da gorjeta
gorjeta = (porcentagem_gorjeta / 100) * valor_conta  # Calcula o valor da gorjeta

# Passo 03: Calcular o total a pagar
total_a_pagar = valor_conta + gorjeta  # Calcula o total a pagar

# Passo 04: Exibir os resultados formatados
print(f"Valor da gorjeta: R$ {gorjeta:.2f}")  # Exibe o valor da gorjeta formatado com duas casas decimais
print(f"Total a pagar: R$ {total_a_pagar:.2f}")  # Exibe o total a pagar formatado com duas casas decimais