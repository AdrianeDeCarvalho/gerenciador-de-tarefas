import json

ARQUIVO_TAREFAS = 'tarefas.json'
tarefas = []
proximo_id = 1


def carregar_tarefas():
    '''Carrega as tarefas de um arquivo JSON para a lista global 'tarefas'. 
    Inicializa 'proximo_id' com base nos IDs existentes ou como 1 se não houver tarefas.'''
    global tarefas, proximo_id
    try:
        with open(ARQUIVO_TAREFAS, 'r', encoding='utf-8') as arquivo:
            dados_carregados = json.load(arquivo)
            tarefas.extend(dados_carregados) # Adicina os dados carregados à lista global 'tarefas'.

            # Encontrar o próximo ID disponível para evitar repetições.
            if tarefas:
                proximo_id = max(t['id'] for t in tarefas) + 1
            else:
                proximo_id = 1
    except (FileNotFoundError, json.JSONDecodeError):
        # Se o arquivo não existe ou está corrompido, inicia com lista vazia.
        tarefas.clear()
        proximo_id = 1


def salvar_tarefas():
    '''Salva a lista global de tarefas em um arquivo JSON para garantir persistência.'''
    try:
        with open(ARQUIVO_TAREFAS, 'w', encoding='utf-8') as arquivo:
            json.dump(tarefas, arquivo, indent=4, ensure_ascii=False)
    except IOError as e:
        print(f'\nErro ao salvar o arquivo: {e}')


def adicionar_tarefa():
    '''Solicita o nome de uma nova tarefa e a adiciona à lista global 'tarefas' com um ID único e status 'Pendente'.'''
    global proximo_id
    nome = input("\nDigite o nome da tarefa: ")

    nova_tarefa = {'id': proximo_id, 'nome': nome, 'concluido': False}
    tarefas.append(nova_tarefa)
    proximo_id += 1

    print(f"\nTarefa '{nome}' adicionada com sucesso!")
    salvar_tarefas()


def visualizar_tarefas():
    '''Itera sobre a lista de tarefas, exibindo cada tarefa e seu status (concluída ou pendente).'''
    if not tarefas:
        print('\nNenhuma tarefa cadastrada.')
    
    else:
        for tarefa in tarefas:
            status = "Concluída" if tarefa['concluido'] else "Pendente"
            print(f"\nID: {tarefa['id']} | Nome: {tarefa['nome']} | Status: {status}")


def marcar_concluida():
    '''Solicita o ID de uma tarefa e a marca como concluída, atualizando seu status.'''
    visualizar_tarefas() # Exibir as tarefas para o usuário escolher qual marcar
    if not tarefas:
        return # Sai da função se não houver tarefas para evitar erros
    
    try:
        id_tarefa = int(input("\nDigite o ID da tarefa para marcar como concluída: "))
        encontrou_tarefa = False
        for tarefa in tarefas:
            if tarefa['id'] == id_tarefa:
                tarefa['concluido'] = True
                encontrou_tarefa = True
                print(f"\nTarefa ID {id_tarefa} marcada como concluída com sucesso!")
                break # Encontrou e marcous, pode sair do loop
                
        if encontrou_tarefa: # Vai salvar apenas se a tarefa foi encontrada e modificada.
            salvar_tarefas()
        else: # Se o loop terminou e não encontrou, o ID não existe.
            print('\nID de tarefas não encontrado.')
    except ValueError:
        print('\nEntrada inválida. Por favor, digite um número.')


def editar_tarefa():
    '''Permite ao usuário editar o nome de uma tarefa existente, buscando-a pelo ID.'''
    visualizar_tarefas()
    if not tarefas:
        return
    
    try:
        id_tarefa = int(input('\nDigite o ID da tarefa que deseja renomer: '))

        tarefa_encontrada = None # Gardar a tarefa encontrada em uma variável.
        for t in tarefas:
            if t['id'] == id_tarefa:
                tarefa_encontrada = t
                break # Encontrou, pode sair do loop.

        if tarefa_encontrada:
            novo_nome_tarefa = input(f"\nDigite o novo nome para a tarefa '{tarefa_encontrada['nome']}': ")
            tarefa_encontrada['nome'] = novo_nome_tarefa
            print(f"\nTarefa '{novo_nome_tarefa}' atualizada com sucesso!")
            salvar_tarefas()
        else:
            print('\nID de tarefa não encontrado.')
    except ValueError:
        print('\nEntrada inválida. Por favor, digite um número.')


def remover_tarefa():
    '''Remove uma tarefa da lista pelo seu ID, atualizando a lista de tarefas.'''
    global tarefas
    # Exibir as tarefas para o usuário escolher qual remover.
    visualizar_tarefas()
    if not tarefas:
        return
    
    try:
        id_tarefa = int(input("\nDigite o ID da tarefa para remover: "))
        tarefas_restantes = [t for t in tarefas if t['id'] != id_tarefa]
        
        if len(tarefas_restantes) < len(tarefas):
            tarefas = tarefas_restantes
            print(f"\nTarefa de ID {id_tarefa} removida com sucesso!")
            salvar_tarefas()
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
        print("4. Editar Tarefa")
        print("5. Remover Tarefa")
        print("6. Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == '1':
            adicionar_tarefa()

        elif opcao == '2':
            visualizar_tarefas()

        elif opcao == '3':
            marcar_concluida()

        elif opcao == '4':
            editar_tarefa()

        elif opcao == '5':
            remover_tarefa()

        elif opcao == '6':
            print('\nSaindo do gerenciador de tarefas. Até mais!')
            break

        else:
            print('Opção inválida. Por favor, tente novamente.')

# Executar o menu principal quando o script é iniciado.
if __name__ == "__main__":
    carregar_tarefas()
    menu_principal()

