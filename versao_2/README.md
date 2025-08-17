# Gerenciador de Tarefas - Versão 2: Persistência de Dados com JSON

Esta versão do gerenciador de tarefas aborda a principal limitação da Versão 1: a perda de dados ao fechar o programa. Agora, todas as tarefas são salvas em um arquivo JSON e carregadas automaticamente ao iniciar o sistema, garantindo a persistência das informações.

---

### Funcionalidades:
* **Adicionar Tarefa** Permite adicionar uma nova tarefa na sua lista de tarefas.
* **Visualizar Tarefas** Exibe a lista completa de tarefas e seu status.
* **Marcar Tarefa como Concluída** Altera o status de uma tarefa de "Pendente" para "Concluída".
* **Remover Tarefa** Apague uma tarefa da sua lista.
* **Salvar e Carregar Tarefas** Permite que o programa salve e carregue automaticamente as tarefas do arquivo `tarefas.json´, garantindo que seus dados não se percam.
* **Sair** Encerrar o programa.

---

### O que esta versão demonstra:
* **Fundamentos de Python:** Domínio de estruturas de controle (`if/else`,`while`), loops (`for`), funções, e uso de listas e dicionários.
* **Manipulação de Arquivos e JSON:** Habilidade de ler e escrever em arquivos de texto, e de serializar/desserializar dados usando o formato JSON para persistência.
* **Persistência de Dados:** Resolução do problema de perda de dados, criando um sistema com armazenamento permanente.

---

### Tecnologias Utilizadas:
* **Python:** Linguagem de programação principal.
* **Módulo `json`:** Módulo padrão do Python utilizado para ler e escrever dados no formato JSON, garantindo a persistência das tarefas.

---

### Como Rodar:

Siga os passos abaixo para executar esta versão do sistema:

1.  Certifique-se de ter **Python** instalado em sua máquina.
2.  Navegue até a pasta `versao_2/` no seu terminal.
3.  **Execute o script principal:**
    ```bash
    python app_tarefas.py
    ```

---

### 📁 Código:
* `app_tarefas.py`: O código principal, agora com as funções de leitura e escrita de arquivos JSON.
* `tarefas.json`: O arquivo de dados que armazena todas as tarefas.

---

[⬅️ Voltar ao README Principal](https://github.com/AdrianeDeCarvalho/gerenciador-de-tarefas)