def validar_cpf(cpf):
    # Passo 02 - Verificar se o CPF contém apenas números
    if not cpf.isdigit():
        return "Erro: O CPF deve conter apenas números."
    # Passo 03 - Verificar se o CPF tem exatamente 11 dígitos
    if len(cpf) != 11:
        return "Erro: O CPF deve ter exatamente 11 dígitos."
    # Passo 04 - Exibir a validação do CPF
    return "CPF válido."
 
# Passo 01 - Receber os dados de entrada
cpf = input("Digite seu CPF: ")
print(validar_cpf(cpf))