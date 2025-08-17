from rich.console import Console
from rich.table import Table 
import json

ARQUIVO_TAREFAS = 'tarefas.json'
tarefas = []
proximo_id = 1

console = Console()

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
    while True:
        nome = input("\nDigite o nome da tarefa: ").strip()
        if nome: # Se o nome não estiver vazio após remover espaços, pode sair do loop
            break
        else:
            print('\nO nome da tarefa não pode ser vazio. Por favor, digite um nome válido.')

    nova_tarefa = {'id': proximo_id, 'nome': nome, 'concluido': False}
    tarefas.append(nova_tarefa)
    proximo_id += 1

    print(f"\nTarefa '{nome}' adicionada com sucesso!")
    salvar_tarefas()


def visualizar_tarefas(lista_tarefas=None):
    '''Exibe as tarefas de uma lista específica (ou todas as tarefas se nenhuma for fornecida) em um formato de tabela colorida.'''
    # Se nenhuma lista for forneciada, use a lista global.
    if lista_tarefas is None:
        lista_tarefas = tarefas

    if not lista_tarefas:
        console.print("[bold yellow]\nNenhuma tarefa cadastrada.[/bold yellow]") 
        return
    
    table = Table(title="[bold blue]Suas Tarefas[/bold blue]", border_style="cyan") # Título da tabela e estilo da borda
    
    # Adicionando colunas com seus estilos
    table.add_column("ID", style="cyan", justify="center", width=5) # justify para centralizar, width para largura
    table.add_column("Nome da Tarefa", style="magenta", justify="left")
    table.add_column("Status", justify="center") # O estilo da cor será aplicado na linha

    for tarefa in lista_tarefas:
        status_text = "Concluída" if tarefa['concluido'] else "Pendente"
        # Escolha cores. Ex: verde para concluída, laranja avermelhado para pendente
        status_color = "green" if tarefa['concluido'] else "red" 

        table.add_row(
            str(tarefa['id']), # ID precisa ser string para add_row
            tarefa['nome'],
            f"[{status_color}]{status_text}[/{status_color}]" # Rich Mark-up para aplicar cor
        )
    
    console.print(table) # Imprime a tabela no console


def marcar_concluida():
    '''Solicita o ID de uma tarefa e a marca como concluída, atualizando seu status.'''
    visualizar_tarefas() # Exibir as tarefas para o usuário escolher qual marcar
    if not tarefas:
        return # Sai da função se não houver tarefas para evitar erros
    
    while True:
        try:
            id_tarefa = int(input("\nDigite o ID da tarefa para marcar como concluída: "))
            # Verificar se o ID existe na lista de tarefas.
            encontrou_tarefa = False
            for tarefa in tarefas:
                if tarefa['id'] == id_tarefa:
                    encontrou_tarefa = True
                    break # Encontrou a tarefa, pode sair do loop.
                    
            if encontrou_tarefa: 
               break # ID válido e existente, sai do loop de validação.
            else: 
                print(f"\nID '{id_tarefa}' de tarefas não encontrado.")
        except ValueError:
            print('\nEntrada inválida. Por favor, digite um número inteiro.')

    for tarefa in tarefas:
        if tarefa['id'] == id_tarefa:
            tarefa['concluido'] = True
            print(f'Tarefa com ID {id_tarefa} marcado como concluída com sucesso!')
            salvar_tarefas()
            visualizar_tarefas()
            break


def editar_tarefa():
    '''Permite ao usuário editar o nome de uma tarefa existente, buscando-a pelo ID.'''
    visualizar_tarefas()
    if not tarefas:
        return
    
    while True:
        try:
            id_tarefa = int(input('\nDigite o ID da tarefa que deseja renomer: '))

            tarefa_encontrada = None # Gardar a tarefa encontrada em uma variável.
            for t in tarefas:
                if t['id'] == id_tarefa:
                    tarefa_encontrada = t
                    break # Encontrou, pode sair do loop.

            if tarefa_encontrada:
                while True:
                    novo_nome_tarefa = input(f"\nDigite o novo nome para a tarefa '{tarefa_encontrada['nome']}': ").strip()
                    if novo_nome_tarefa:
                        break
                    else:
                        print('O novo nome da tarefa não pode ser vazio. Por favor, digite um nome válido.')

                tarefa_encontrada['nome'] = novo_nome_tarefa
                print(f"\nTarefa '{novo_nome_tarefa}' atualizada com sucesso!")
                salvar_tarefas()
                break
            else:
                print(f"\nID '{id_tarefa}' não encontrado. Por favor, digite um número de ID válido.")
        except ValueError:
            print('\nEntrada inválida. Por favor, digite um número.')


def remover_tarefa():
    '''Remove uma tarefa da lista pelo seu ID, atualizando a lista de tarefas.'''
    global tarefas
    # Exibir as tarefas para o usuário escolher qual remover.
    visualizar_tarefas()
    if not tarefas:
        return
    
    while True:
        try:
            id_tarefa = int(input("\nDigite o ID da tarefa para remover: "))
            tarefas_restantes = [t for t in tarefas if t['id'] != id_tarefa]
            
            if len(tarefas_restantes) < len(tarefas):
                tarefas = tarefas_restantes
                print(f"\nTarefa de ID {id_tarefa} removida com sucesso!")
                salvar_tarefas()
                break
            else:
                print(f"\nID '{id_tarefa}' não encontrado. Por favor, digite um número de ID válido.")
        except ValueError:
            print('\nEntrada inválida. Por favor, digite um número.')


def buscar_tarefas():
    '''Permite buscar tarefas por um termo no nome e exibe os resultados em uma tabela.'''
    termo_busca = input('Digite um termo para buscar: ').strip().lower()

    if not termo_busca:
        console.print("[bold red]O termo de busca não pode ser vazio.[/bold red]")
        return
    
    # List comprehension para encontrar todas as tarefas correspondentes
    tarefas_encontradas = [
        tarefa for tarefa in tarefas 
        if termo_busca in tarefa['nome'].lower()
    ]
        
    if tarefas_encontradas:
        console.print(f"\n[bold green]Tarefas encontradas para '{termo_busca}':[/bold green]")
        # Chama a função de visualização com a lista filtrada
        visualizar_tarefas(tarefas_encontradas)
    else:
        console.print(f"\n[bold yellow]Nenhuma tarefa encontrada com o termo '{termo_busca}'.[/bold yellow]")


def menu_principal():
    while True:
        print("\n--- Gerenciador de Tarefas ---")
        print("1. Adicionar Tarefa")
        print("2. Visualizar Tarefas")
        print("3. Marcar Tarefa como Concluída")
        print("4. Editar Tarefa")
        print('5. Buscar Tarefas')
        print("6. Remover Tarefa")
        print("7. Sair")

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
            buscar_tarefas()
        
        elif opcao == '6':
            remover_tarefa()

        elif opcao == '7':
            print('\nSaindo do gerenciador de tarefas. Até mais!')
            break

        else:
            print('Opção inválida. Por favor, tente novamente.')

# Executar o menu principal quando o script é iniciado.
if __name__ == "__main__":
    carregar_tarefas()
    menu_principal()

