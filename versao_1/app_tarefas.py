tarefas = []
proximo_id = 1

def adicionar_tarefa():
    '''Implementar a lógica para criar o dicionário de tarefa e adicioná-lo à lista 'tarefas'.'''

    global proximo_id
    nome = input("Digite o nome da tarefa: ")

    nova_tarefa = {'id': proximo_id, 'nome': nome, 'concluido': False}
    tarefas.append(nova_tarefa)
    proximo_id += 1

    print(f"\nTarefa '{nome}' adicionada com sucesso!")


def visualizar_tarefas():
    '''Itera sobre a lista de tarefas, exibindo cada tarefa e seu status (concluída ou pendente).'''

    if not tarefas:
        print('\nNenhuma tarefa cadastrada.')
    
    else:
        for tarefa in tarefas:
            status = "Concluída" if tarefa['concluido'] else "Pendente"
            print(f"\nID: {tarefa['id']} | Nome: {tarefa['nome']} | Status: {status}")


def marcar_concluida():
    '''Implementar a lógica para encontrar a tarefa pelo ID e mudar seu status para True.'''

    # Exibir as tarefas para o usuário escolher qual marcar
    visualizar_tarefas()
    if not tarefas:
        return
    
    try:
        id_tarefa = int(input("\nDigite o ID da tarefa para marcar como concluída: "))
        for tarefa in tarefas:
            if tarefa['id'] == id_tarefa:
                tarefa['concluido'] = True
                print(f"\nTarefa ID {id_tarefa} marcada como concluída com sucesso!")
                return
        print('\nID de tarefas não encontrado.')
    except ValueError:
        print('\nEntrada inválida. Por favor, digite um número.')


def remover_tarefa():
    '''Implementar a lógica para remover a tarefa da lista 'tarefas' pelo ID.'''
    # Exibir as tarefas para o usuário escolher qual remover.
    visualizar_tarefas()
    if not tarefas:
        return
    
    try:
        id_tarefa = int(input("\nDigite o ID da tarefa para remover: "))
        tarefas_restantes = [t for t in tarefas if t['id'] != id_tarefa]
        
        if len(tarefas_restantes) < len(tarefas):
            global tarefas
            tarefas = tarefas_restantes
            print(f"\nTarefa ID {id_tarefa} removida com sucesso!")
        else:
            print('\nID de tarefa não encontrado.')
    except ValueError:
        print('\nEntrada inválida. Por favor, digite um número.')


def menu_principal():
    while True:
        print("\n--- Gerenciador de Tarefas ---")
        print("1. Adicionar Tarefa")
        print("2. Visualizar Tarefas")
        print("3. Marcar Tarefa como Concluída")
        print("4. Remover Tarefa")
        print("5. Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == '1':
            adicionar_tarefa()

        elif opcao == '2':
            visualizar_tarefas()

        elif opcao == '3':
            marcar_concluida()

        elif opcao == '4':
            remover_tarefa()

        elif opcao == '5':
            print('Saindo do gerenciador de tarefas. Até mais!')
            break

        else:
            print('Opção inválida. Por favor, tente novamente.')

# Executar o menu principal quando o script é iniciado.
if __name__ == "__main__":
    menu_principal()

