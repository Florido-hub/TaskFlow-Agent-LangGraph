## Testes para apresentação

### 1. Consulta geral
- Quais tarefas eu tenho cadastradas atualmente? Organize por prioridade e informe os prazos.

*Demonstra: consulta à API, interpretação dos dados e organização da resposta.*

### 2. Consulta contextual
- Qual é a tarefa que vence primeiro? E qual é a prioridade dela?

*Demonstra: identificação da tarefa mais urgente e associação entre informações.*

### 3. Criação de tarefa
- Crie uma tarefa chamada "Estudar arquitetura de microsserviços", com a descrição "Estudar comunicação entre serviços, descoberta de serviços e padrões de resiliência", prioridade alta e prazo para 15 de janeiro de 2027.

*Demonstra: extração de parâmetros da linguagem natural, validação e criação pela API.*

### 4. Atualização de tarefa
- Altere a prioridade da tarefa "Estudar Docker Compose" para alta.

*Demonstra: identificação de uma tarefa existente e atualização parcial, preservando os demais campos.*

### 5. Conclusão de tarefa
- Marque a tarefa "Estudar Docker Compose" como concluída.

*Demonstra: identificação da tarefa e execução da operação correspondente.*

### 6. Human-in-the-Loop
- Quero excluir a tarefa "Revisar documentação da API".

#### Quando o agente solicitar confirmação, responda:
- Não, mudei de ideia. Cancele a exclusão.

*Demonstra: interrupção do grafo com interrupt, retomada com Command e cancelamento seguro da operação.*

### 7. Criação com dado inválido (data passada)

- Crie uma tarefa chamada "Revisar conceitos de Java", com a descrição "Revisar os principais conceitos de orientação a objetos e praticar exercícios", prioridade média e prazo para 20 de novembro de 2026.

*Demonstra: validação de dados, identificação de uma data inválida e tratamento do erro retornado pela API, sem criar a tarefa.*