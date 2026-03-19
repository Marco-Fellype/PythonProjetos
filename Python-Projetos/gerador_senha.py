import random
 
def gerar_senha():
    # Passo 01 - Definir os conjuntos de caracteres
    maiusculas = "ABCDEFGHIJKLMNOPQRSTUVWXYZ" # Define as letras maiúsculas
    minusculas = "abcdefghijklmnopqrstuvwxyz" # Define as letras minúsculas
    numeros = "0123456789" # Define os números
    especiais = "!@#$%&*" # Define os caracteres especiais
 
    # Passo 02 - Garantir a inclusão de pelo menos um caractere de cada categoria
    senha = [
        random.choice(maiusculas), # Escolhe uma letra maiúscula aleatória
        random.choice(minusculas), # Escolhe uma letra minúscula aleatória
        random.choice(numeros), # Escolhe um número aleatório    
        random.choice(especiais) # Escolhe um caractere especial aleatório   
    ]
 
    # Passo 03 - Completar a senha com caracteres aleatórios
    todos_caracteres = maiusculas + minusculas + numeros + especiais # Junta todos os caracteres possíveis
    senha.extend(random.choices(todos_caracteres, k=8)) # Adiciona 8 caracteres aleatórios à senha
    
    # Passo 04 - Embaralhar a senha para garantir aleatoriedade
    random.shuffle(senha) # Embaralha a ordem dos caracteres na senha
    return ''.join(senha) # Converte a lista de caracteres em uma string
 
# Passo 05 - Exibir a senha gerada
print(f"Senha gerada: {gerar_senha()}") # Imprime a senha gerada