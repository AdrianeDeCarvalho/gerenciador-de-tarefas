# Gerenciador de Tarefas - Versão 4: Interface de Usuário Aprimorada com Rich

Esta versão foca em aprimorar a experiência do usuário com a introdução da biblioteca `rich`, que permite a criação de tabelas coloridas e formatadas no terminal. O código em si (lógica de negócio) permanece o mesmo da Versão 3, mas a aprimoração é visualmente mais profissional.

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
* **Uso de Bibliotecas Externas:** Demonstra a habilidade de integrar e utilizar ferramentas de terceiros para melhoraro projeto.
* **Aprimoramento da Experiência do Usuário (UX)** Mostra minha preocupação com a apresentação e facilidade de uso do programa, criando uma interface mais profissional e legível.

---

### Tecnologias Utilizadas:
* **Python:** Linguagem de programação principal.
* **Módulo `json`:** Módulo padrão do Python utilizado para ler e escrever dados no formato JSON, garantindo a persistência das tarefas.
* **Rich (`rich`):** Biblioteca externa para aprimorar a interface de usuário no terminal com cores e formatação de tabelas.

---

### Como Rodar:

Siga os passos abaixo para executar esta versão do sistema:

1.  Certifique-se de ter **Python** instalado em sua máquina.
2.  Navegue até a pasta `versao_4/` no seu terminal.
3.  Crie e ative o ambiente virtual (recomendado):
    ```bash
    python -m venv venv
    # No Windows:
    .\venv\Scripts\activate
    # No macOS/Linux:
    source venv/bin/activate
    ```
4.  **Instale as dependências** do projeto:
    ```bash
    pip install rich
    ```
    Ou, se você já tiver o arquivo `requirements.txt`:
    ```bash
    pip install -r requirements.txt
    ```
5.  **Execute o script principal:**
    ```bash
    python app_tarefas.py
    ```

---

### 📁 Código:
* `app_tarefas.py`: O código principal, agora com as funções de visualização atualizadas para usar a biblioteca rich, proporcionando uma experiência visual aprimorada.
* `tarefas.json`: O arquivo de dados que armazena todas as tarefas.

---

[⬅️ Voltar ao README Principal](https://github.com/AdrianeDeCarvalho/gerenciador-de-tarefas)
