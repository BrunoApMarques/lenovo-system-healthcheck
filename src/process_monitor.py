import psutil


CRITICAL_PROCESSES = [
    "python.exe",  # exemplo, pode ajustar
]


def check_critical_processes():
    """
    Verifica se processos considerados 'críticos' estão em execução.
    Retorna uma tupla: (processos_encontrados, processos_nao_encontrados)
    """
    running = [p.name() for p in psutil.process_iter(attrs=["name"])]

    found = []
    missing = []

    for proc in CRITICAL_PROCESSES:
        if proc in running:
            found.append(proc)
        else:
            missing.append(proc)

    return found, missing


def classify_process_status(missing):
    """
    Se algum processo crítico estiver faltando, status é 'critico'.
    Caso contrário, 'normal'.
    """
    if missing:
        return "critico"
    return "normal"
