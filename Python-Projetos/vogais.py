def contar_vogais(texto):  
    vogais = "aeiou"  # Variável contendo todas as vogais
    quantidade = 0  # Inicializa a contagem de vogais
 
    for letra in texto.lower():  # Percorre cada letra do texto (convertido para minúsculas)
        if letra in vogais:  # Verifica se a letra é uma vogal
            quantidade += 1  # Incrementa a contagem se for vogal
 
    return quantidade  # Retorna o número total de vogais encontradas
 
texto = input("Digite um texto: ") # Solicita ao usuário que digite um texto
 
print(f"O texto contém {contar_vogais(texto)} vogais.") # Exibe a contagem formatada na tela