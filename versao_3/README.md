# Gerenciador de Tarefas - Versão 3: Melhorias na Usabilidade e Validações

Esta versão do gerenciador de tarefas concentra-se em aprimorar a usabilidade e a robustez do sistema. Foram adicionadas validações de entrada do usuário para prevenir erros e uma nova funcionalidade que permite editar o nome de tarefas existentes.

---

### Funcionalidades:
* **Adicionar Tarefa** Permite adicionar uma nova tarefa na sua lista de tarefas.
* **Visualizar Tarefas** Exibe a lista completa de tarefas e seu status.
* **Marcar Tarefa como Concluída** Altera o status de uma tarefa de "Pendente" para "Concluída".
* **Editar Tarefa** Permite "renomear" tarefas já existentes.
* **Remover Tarefa** Apaga uma tarefa da sua lista.
* **Salvar e Carregar Tarefas** Permite que o programa salve e carregue automaticamente as tarefas do arquivo `tarefas.json`, garantindo que seus dados não se percam.
* **Sair** Encerra o programa.

---

### O que esta versão demonstra:
* **Fundamentos de Python:** Domínio de estruturas de controle (`if/else`, `while`), loops (`for`), funções, e uso de listas e dicionários.
* **Manipulação de Arquivos e JSON:** Habilidade de ler e escrever em arquivos de texto, e de serializar/desserializar dados usando o formato JSON para persistência.
* **Tratamento de Exceções:** Uso de blocos `try...except` para lidar de forma segura com erros de entrada do usuário, como digitar texto onde era esperado um número.
* **Validação de Dados:** Implementação de lógicas para garantir que os dados inseridos pelo usuário são válidos e completos.
* **Desenvolvimento de Lógica Complexa:** Criação de um fluxo para buscar, encontrar e atualizar uma tarefa específica, demonstrando a capacidade de desenvolver funcionalidades mais elaboradas.

---

### Tecnologias Utilizadas:
* **Python:** Linguagem de programação principal.
* **Módulo `json`:** Módulo padrão do Python utilizado para ler e escrever dados no formato JSON, garantindo a persistência das tarefas.

---

### Como Rodar:

Siga os passos abaixo para executar esta versão do sistema:

1.  Certifique-se de ter **Python** instalado em sua máquina.
2.  Navegue até a pasta `versao_3/` no seu terminal.
3.  **Execute o script principal:**
    ```bash
    python app_tarefas.py
    ```

---

### 📁 Código:
* `app_tarefas.py`: Código principal, agora com as funções de edição e tratamento de erros.
* `tarefas.json`: O arquivo de dados que armazena todas as tarefas.

---

[⬅️ Voltar ao README Principal](https://g