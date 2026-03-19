def gerenciador_tarefas():
    tarefas = []  # Passo 01: Inicializa uma lista vazia para armazenar as tarefas

    while True:  # Passo 02: Loop principal para manter o programa rodando até que o usuário escolha sair
        print("\n1. Adicionar tarefa")
        print("2. Visualizar tarefas")
        print("3. Remover tarefa")
        print("4. Sair")
        
        opcao = input("Escolha uma opção: ")  # Solicita ao usuário que escolha uma opção do menu

        if opcao == "1":  # Passo 03: Adicionar uma tarefa
            tarefa = input("Digite a tarefa: ").strip()  # Solicita ao usuário que digite a tarefa e remove espaços extras
            if tarefa:  # Verifica se a string da tarefa não está vazia
                tarefas.append(tarefa)  # Adiciona a tarefa à lista
                print("Tarefa adicionada!")
            else:
                print("Erro: A tarefa não pode estar vazia.")  # Exibe uma mensagem de erro se a tarefa estiver vazia

        elif opcao == "2":  # Passo 04: Visualizar tarefas
            if tarefas:  # Verifica se a lista de tarefas não está vazia
                print("\nTarefas:")
                for i, tarefa in enumerate(tarefas, 1):  # Itera sobre a lista de tarefas e exibe cada tarefa com um número
                    print(f"{i}. {tarefa}")
            else:
                print("Nenhuma tarefa cadastrada.")  # Exibe uma mensagem se não houver tarefas na lista

        elif opcao == "3":  # Passo 05: Remover tarefa
            if not tarefas:  # Verifica se a lista de tarefas está vazia
                print("Erro: Nenhuma tarefa para remover.")
                continue  # Volta para o início do loop
            
            try:
                indice = int(input("Digite o número da tarefa a ser removida: ")) - 1  # Solicita o número da tarefa a ser removida e converte para um índice
                if 0 <= indice < len(tarefas):  # Verifica se o índice é válido
                    removida = tarefas.pop(indice)  # Remove a tarefa da lista usando o índice
                    print(f"Tarefa '{removida}' removida!")
                else:
                    print("Erro: Índice inválido! Digite um número válido.")  # Exibe uma mensagem de erro se o índice for inválido
            except ValueError:
                print("Erro: Entrada inválida! Digite um número.")  # Exibe uma mensagem de erro se a entrada não for um número

        elif opcao == "4":  # Passo 06: Sair
            print("Saindo do gerenciador de tarefas. Até mais!")
            break  # Encerra o loop

        else:
            print("Erro: Opção inválida! Escolha uma opção entre 1 e 4.")  # Exibe uma mensagem de erro se a opção for inválida

gerenciador_tarefas()  # Chama a função para iniciar o gerenciador de tarefas