import os

os.system("")  # ativa cores ANSI no terminal do Windows (cmd/PowerShell)

CIANO = "\033[96m"
VERDE = "\033[92m"
CINZA = "\033[90m"
NEGRITO = "\033[1m"
RESET = "\033[0m"


def exibir_banner():
    largura = 54
    borda = "═" * largura

    def linha(texto="", cor=""):
        return f"{CIANO}║{RESET}{cor}{texto.center(largura)}{RESET}{CIANO}║{RESET}"

    print()
    print(f"{CIANO}╔{borda}╗{RESET}")
    print(linha())
    print(linha("✦  T A S K F L O W   A G E N T  ✦", NEGRITO + CIANO))
    print(linha())
    print(linha("Seu assistente de tarefas com IA", CINZA))
    print(linha())
    print(f"{CIANO}╠{borda}╣{RESET}")
    print(linha("Digite sua pergunta ou tarefa", VERDE))
    print(linha("Digite 'q' para encerrar", CINZA))
    print(f"{CIANO}╚{borda}╝{RESET}")
    print()