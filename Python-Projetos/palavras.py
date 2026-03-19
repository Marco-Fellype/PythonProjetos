texto = input("Digite um texto: ") # Recebe o texto do usuário
 
palavras_longas = [] # Cria uma lista vazia para armazenar as palavras longas
 
for palavra in texto.split(): # Divide o texto em palavras e percorre cada uma
    if len(palavra) > 10: # Verifica se a palavra tem mais de 10 letras
        palavras_longas.append(palavra) # Adiciona a palavra à lista de palavras longas
 
if palavras_longas: # Verifica se a lista de palavras longas não está vazia
    print("Palavras longas encontradas:") # Imprime a mensagem de que encontrou palavras longas
    for palavra in palavras_longas: # Percorre a lista de palavras longas
        print(palavra) # Imprime cada palavra longa
else: # Se não encontrou palavras longas
    print("Nenhuma palavra longa foi encontrada no texto.") # Imprime a mensagem informando que não encontrou palavras longas