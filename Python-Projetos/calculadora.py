def somar(num1, num2):
    return num1 + num2
 
def subtrair(num1, num2):
    return num1 - num2
 
def multiplicar(num1, num2):
    return num1 * num2
 
def dividir(num1, num2):
    if num2 == 0:
        raise ZeroDivisionError # Levanta um erro se o segundo número for zero
    return num1 / num2
 
def calculadora():
    try:
        num1 = float(input("Digite o primeiro número: ")) # Pede o primeiro número
        operacao = input("Escolha a operação (+, -, *, /): ") # Pede a operação
        num2 = float(input("Digite o segundo número: ")) # Pede o segundo número
 
        if operacao == "+":
            resultado = somar(num1, num2) # Chama a função somar
        elif operacao == "-":
            resultado = subtrair(num1, num2) # Chama a função subtrair
        elif operacao == "*":
            resultado = multiplicar(num1, num2) # Chama a função multiplicar
        elif operacao == "/":
            resultado = dividir(num1, num2) # Chama a função dividir
        else:
            print("Operação inválida!") # Imprime se a operação for inválida
            return
 
        print(f"Resultado: {resultado}") # Imprime o resultado
 
    except ValueError:
        print("Erro: Entrada inválida. Digite apenas números.") # Imprime se a entrada não for um número
    except ZeroDivisionError:
        print("Erro: Divisão por zero não é permitida.") # Imprime se houver divisão por zero
 
calculadora()