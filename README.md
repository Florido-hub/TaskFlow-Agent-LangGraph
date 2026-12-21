# TaskFlow Agent — LangGraph

[![NPM](https://img.shields.io/npm/l/react)](https://github.com/Florido-hub/TaskFlow-Agent-Langgraph/blob/main/LICENSE)

Assistente virtual para gerenciamento de tarefas por meio de linguagem natural, desenvolvido em Python com **LangGraph** e **LangChain**. O agente interpreta solicitações do usuário, decide quando utilizar ferramentas e executa operações por meio da API REST do [TaskFlow](https://github.com/Florido-hub/TaskFlow).

O projeto explora a construção de agentes com uso de ferramentas (*tool calling*), gerenciamento de estado, integração com serviços externos e avaliação de respostas utilizando **DeepEval** e **LLM-as-a-Judge**.

## Funcionalidades

- **Consultar tarefas:** recuperar e apresentar as tarefas cadastradas.
- **Criar tarefas:** interpretar os dados fornecidos em linguagem natural e solicitar informações obrigatórias quando necessário.
- **Atualizar tarefas:** modificar informações de tarefas existentes.
- **Iniciar tarefas:** alterar o status de uma tarefa para em andamento.
- **Concluir tarefas:** marcar uma tarefa como concluída.
- **Excluir tarefas:** solicitar confirmação antes de executar uma exclusão.
- **Conversação natural:** compreender solicitações em português brasileiro.
- **Uso de ferramentas:** decidir dinamicamente quando uma operação exige interação com a API.

## Arquitetura

O agente utiliza o LangGraph para organizar sua execução em um grafo de estados (*StateGraph*).

A arquitetura possui dois nós principais:

- **Agent:** recebe o estado da conversa, envia o histórico e o prompt ao modelo e interpreta a solicitação. O modelo decide se precisa executar alguma ferramenta.
- **Tools:** executa as ferramentas solicitadas pelo modelo, realizando as operações necessárias na API TaskFlow.

As transições entre os nós são controladas por arestas condicionais. Quando o modelo solicita uma ferramenta, o fluxo é direcionado ao nó `tools`. Após sua execução, o resultado retorna ao nó `agent`, permitindo que o modelo interprete o retorno e produza uma resposta ao usuário.

### Fluxo de execução

```mermaid
flowchart TD
    A([Início]) --> B[Receber mensagem do usuário]
    B --> C[Recuperar estado da sessão]
    C --> D[LLM: interpretar solicitação]

    D --> E{Precisa executar ferramenta?}

    E -->|Não| F[Gerar resposta textual]
    F --> Z[Atualizar estado e responder]

    E -->|Sim| G{Qual operação?}

    G -->|Consultar| H[Consultar tarefas]
    G -->|Criar| I[Validar dados da tarefa]
    G -->|Atualizar| J[Identificar tarefa e campos]
    G -->|Iniciar| K[Identificar tarefa]
    G -->|Concluir| L[Identificar tarefa]
    G -->|Excluir| M[Identificar tarefa]

    I --> N{Dados suficientes?}
    N -->|Não| O[Solicitar dados faltantes]
    O --> Z
    N -->|Sim| P[Executar ferramenta]

    J --> Q{Dados suficientes?}
    Q -->|Não| O
    Q -->|Sim| R[Executar atualização]

    K --> P
    L --> P
    H --> S[Retornar resultado da API]
    P --> S
    R --> S

    M --> T[Solicitar confirmação]
    T --> U{Usuário confirmou?}
    U -->|Não| V[Cancelar exclusão]
    U -->|Sim| W[Executar exclusão]
    W --> S
    V --> Z

    S --> X[LLM: interpretar resultado]
    X --> Z
    Z --> Y([Fim])
```

### Gerenciamento de estado e sessões

O estado do agente é definido por meio de um `TypedDict`, contendo o histórico de mensagens da conversa.

O LangGraph utiliza um *checkpointer* (`InMemorySaver`) para armazenar o estado das execuções. Cada sessão é identificada por um `thread_id`, permitindo recuperar o histórico correspondente nas próximas interações.

Essa abordagem possibilita manter o contexto da conversa durante a execução da aplicação. Como o armazenamento é em memória, o histórico não é persistido após o encerramento do processo.

### Human-in-the-Loop

Operações sensíveis, como a exclusão de tarefas, exigem confirmação explícita do usuário antes de serem executadas.

Esse mecanismo utiliza os recursos `interrupt` e `Command` do LangGraph para interromper temporariamente a execução, aguardar a decisão do usuário e retomar o fluxo de acordo com a resposta.

- **Confirmação:** a execução é retomada e a exclusão pode ser realizada.
- **Cancelamento:** a operação é interrompida sem excluir a tarefa.

## Tecnologias utilizadas

| Tecnologia | Aplicação |
|---|---|
| Python | Linguagem principal |
| LangChain | Integração com modelos e ferramentas |
| LangGraph | Orquestração do agente e gerenciamento de estado |
| Pydantic | Validação e estruturação de dados |
| Requests | Comunicação HTTP com a API |
| Google Gemini | Modelo de linguagem |
| Ollama | Alternativa para execução local de modelos |
| Pytest | Execução de testes automatizados |
| DeepEval | Avaliação das respostas do agente |
| LLM-as-a-Judge | Avaliação baseada em critérios semânticos |

## Integração com a API TaskFlow

O agente não acessa diretamente o banco de dados. Todas as operações são realizadas por meio de requisições HTTP à API REST do projeto TaskFlow.

Essa separação mantém as responsabilidades independentes:

- **Agente:** interpreta a solicitação, decide a operação e organiza os argumentos.
- **API:** executa as regras de negócio, valida os dados e realiza as alterações.
- **Banco de dados:** persiste as informações das tarefas.

O cliente HTTP está implementado em `config/api_client.py`.

### Operações utilizadas

| Método | Endpoint | Finalidade |
|---|---|---|
| GET | `/tasks` | Consultar tarefas |
| POST | `/tasks` | Criar tarefa |
| PATCH | `/tasks/{id}` | Atualizar tarefa |
| PATCH | `/tasks/{id}/start` | Iniciar tarefa |
| PATCH | `/tasks/{id}/complete` | Concluir tarefa |
| DELETE | `/tasks/{id}` | Excluir tarefa |

> Os endpoints são relativos à URL-base configurada para a API.

## Estrutura do projeto

```text
TaskFlow-Agent-LangGraph/
│
├── application/
│   ├── chatbot/
│   │   ├── nodes/
│   │   │   └── agent_node.py
│   │   ├── agent.py
│   │   ├── edges.py
│   │   ├── graph.py
│   │   └── state.py
│   │
│   └── tools/
│       ├── schema.py
│       └── agent_tools.py
│
├── config/
│   ├── api_client.py
│   ├── model.py
│   └── prompt.txt
│
├── tests/
│   ├── config/
│       ├── golden_dataset.json
│       └── juiz.py
│   ├── RELATORIO.md
│   ├── Test_answerRelevancy.py
│   ├── Test_faithfulness.py
│   └── Test_geval.py
│
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

### Responsabilidade dos principais módulos

| Arquivo | Responsabilidade |
|---|---|
| `graph.py` | Construção e compilação do grafo |
| `state.py` | Definição do estado compartilhado |
| `agent_node.py` | Execução do modelo e interpretação das mensagens |
| `edges.py` | Definição do direcionamento condicional |
| `agent_tools.py` | Definição das ferramentas disponíveis |
| `api_client.py` | Comunicação com a API TaskFlow |
| `model.py` | Inicialização e configuração do modelo |
| `prompt.txt` | Instruções e regras de comportamento do agente |

## Como executar

### 1. Pré-requisitos

- Python 3.11 ou superior.
- API TaskFlow em execução e acessível.
- Chave de API do Google AI Studio ou ambiente Ollama configurado.

### 2. Clonar o repositório

```bash
git clone https://github.com/Florido-hub/TaskFlow-Agent-LangGraph.git
cd TaskFlow-Agent-LangGraph
```

### 3. Criar um ambiente virtual

```bash
python -m venv .venv
```

Ative o ambiente virtual:

**Windows:**

```bash
.venv\Scripts\activate
```

**Linux/macOS:**

```bash
source .venv/bin/activate
```

### 4. Instalar as dependências

```bash
pip install -r requirements.txt
```

### 5. Configurar as variáveis de ambiente

Crie um arquivo `.env` na raiz do projeto, utilizando `.env.example` como referência.

Exemplo:

```env
# Provider do modelo
AI_PROVIDER=google | ollama

# Google AI Studio
GOOGLE_API_KEY=sua_chave_aqui
GEMINI_MODEL=gemini-3.8-flash | gemini-3.5-flash-lite

# Ollama
OLLAMA_URL=http://localhost:11434
OLLAMA_MODEL=qwen3.5:4b

# API TaskFlow
TASKFLOW_API_URL=http://localhost:8080/api

# API TaskFlow
JUIZ_PROVIDER=google | ollama
```

**Configurações importantes:**

- `GOOGLE_API_KEY`: chave de acesso ao Google AI Studio.
- `GEMINI_MODEL`: modelo Gemini utilizado.
- `OLLAMA_URL`: endereço do serviço Ollama.
- `OLLAMA_MODEL`: modelo disponível localmente.
- `TASKFLOW_API_URL`: URL-base da API TaskFlow, sem acrescentar `/tasks`.

A inicialização do modelo deve utilizar o provider correspondente à configuração escolhida.

### 6. Executar o projeto

Com a API TaskFlow em execução e as variáveis de ambiente configuradas, inicie a aplicação pelo ponto de entrada disponibilizado no projeto.

## Avaliação do agente com DeepEval

Além da implementação funcional, o projeto possui uma etapa de avaliação voltada à qualidade das respostas produzidas pelo agente.

A avaliação utiliza o **DeepEval**, com um conjunto de casos de teste (*Golden Dataset*) que representa diferentes solicitações de gerenciamento de tarefas.

Os casos contemplam operações como:

- Consulta de tarefas.
- Criação com dados válidos.
- Solicitações com informações ausentes ou inválidas.
- Atualização de tarefas.
- Início e conclusão de tarefas.
- Solicitação de exclusão e confirmação.

### Métricas utilizadas

**Answer Relevancy**

Avalia se a resposta gerada pelo agente é relevante em relação à solicitação do usuário.

**GEval — Cumprimento dos critérios**

Avalia a resposta com base em critérios definidos para cada caso de teste, utilizando um modelo de linguagem como avaliador.

As avaliações utilizam um modelo independente do agente para atuar como juiz (*LLM-as-a-Judge*).

### Relatório de avaliação

Os resultados dos testes, incluindo as avaliações realizadas e seus respectivos resultados, estão documentados em:

[RELATORIO.md](tests/RELATORIO.md)

> As métricas semânticas avaliam a qualidade das respostas, mas não comprovam isoladamente que uma operação foi executada corretamente na API ou persistida no banco de dados. Para isso, são necessários testes funcionais e de integração.

## Objetivos de aprendizado

Este projeto foi desenvolvido também como oportunidade de estudo e aplicação prática dos seguintes conceitos:

- Construção de agentes com LangGraph.
- Modelagem de fluxos com nós, estados e arestas condicionais.
- Integração de LLMs com ferramentas (*tool calling*).
- Gerenciamento de contexto e sessões com `thread_id`.
- Implementação de Human-in-the-Loop.
- Integração entre agentes de IA e APIs REST.
- Validação de dados e tratamento de entradas incompletas.
- Avaliação de aplicações baseadas em LLMs com DeepEval e LLM-as-a-Judge.

## Projetos relacionados

- [TaskFlow — API de gerenciamento de tarefas](https://github.com/Florido-hub/TaskFlow)
- [TaskFlow-Agent-Frontend](https://github.com/Florido-hub/TaskFlow-Agent-Frontend)

## Licença

Este projeto está licenciado sob a [MIT License](LICENSE).
