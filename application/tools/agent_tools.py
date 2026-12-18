from langchain.tools import tool
from langchain_core.tools import BaseTool

from langgraph.types import interrupt

from config.api_client import create_new_task, get_tasks, update_task, complete_task, start_task, delete_task

@tool
def consultar_tarefas() -> str:
    """
    Consulta as tarefas cadastradas no TaskFlow.
    Utilize quando o usuário perguntar sobre as suas tarefas.
    """

    tarefas = get_tasks()

    return str(tarefas)


@tool
def iniciar_tarefa(task_id : str) -> str:
    """
    Inicia uma tarefa existente no TaskFlow.

    Recebe o UUID da tarefa que deve ser iniciada.
    Utilize quando o usuário solicitar o início de uma tarefa.
    """

    tarefa = start_task(task_id)

    return (str(tarefa))

@tool
def concluir_tarefa(task_id : str) -> str:
    """
    Concluir uma tarefa existente no TaskFlow.

    Recebe o UUID da tarefa que deve ser completada.
    Utilize quando o usuário solicitar a conclusão de uma tarefa.
    """

    tarefa = complete_task(task_id)

    return str(tarefa)


@tool
def criar_tarefa(
    titulo: str,
    descricao: str,
    prioridade: str,
    data_prevista: str
) -> str:
    """
    Cria uma tarefa no TaskFlow.

    Utilize quando o usuário solicitar a criação de uma tarefa.

    Interprete as informações fornecidas pelo usuário e extraia:
    - Título da tarefa.
    - Descrição.
    - Prioridade: HIGH, MEDIUM ou LOW.
    - Data prevista no formato ISO 8601 (YYYY-MM-DD).

    A data pode ser informada em linguagem natural ou em diferentes
    formatos. Converta-a para YYYY-MM-DD antes de chamar a ferramenta.

    Se alguma informação obrigatória estiver ausente ou ambígua,
    não execute a criação. Solicite os dados faltantes ao usuário.
    """

    tarefa = create_new_task(
        titulo,
        descricao,
        prioridade,
        data_prevista
    )

    return str(tarefa)

@tool
def atualizar_tarefa(
        task_id: str,
        titulo: str,
        descricao: str,
        prioridade: str,
        data_prevista: str
) -> str:
    """
    atualiza uma tarefa no TaskFlow.

    Utilize quando o usuário solicitar a atualização de uma tarefa.

    Interprete as informações fornecidas pelo usuário e extraia:
    - Título da tarefa.
    - Descrição.
    - Prioridade: HIGH, MEDIUM ou LOW.
    - Data prevista no formato ISO 8601 (YYYY-MM-DD).

    A data pode ser informada em linguagem natural ou em diferentes
    formatos. Converta-a para YYYY-MM-DD antes de chamar a ferramenta.

    Se alguma informação obrigatória estiver ausente ou ambígua,
    não execute a atualização. Solicite os dados faltantes ao usuário.
     """

    tarefa = update_task(
        task_id,
        titulo,
        descricao,
        prioridade,
        data_prevista
    )

    return str(tarefa)

@tool
def deletar_tarefa(task_id : str) -> str:
    """
    Solicita a exclusao de uma tarefa existente no Taskflow.

    Recebe o UUID da tarefa que deve ser excluída.
    Antes de excluir, solicita confirmação explícita do usuário.
    """
    confirmacao = interrupt({
        "tipo": "confirmar_exclusao",
        "mensagem":(
            "Você realmente deseja excluir essa tarefa?"
            "Essa operação não poderá ser desfeita"),
        "task_id": task_id,
    })

    if not confirmacao:
        return "Exclusão cancelada pelo usuário. A tarefa foi mantida!"

    delete_task(task_id)

    return str("Tarefa deletada com sucesso!")


TOOLS: list[BaseTool] = [
    consultar_tarefas,
    criar_tarefa,
    atualizar_tarefa,
    iniciar_tarefa,
    concluir_tarefa,
    deletar_tarefa
]