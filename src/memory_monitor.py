import psutil


def get_memory_status():
    """
    Retorna um dicionário com informações básicas de memória.
    """
    mem = psutil.virtual_memory()
    return {
        "total": mem.total,
        "available": mem.available,
        "percent": mem.percent,
    }


def classify_memory(used_percent: float) -> str:
    """
    Classifica o uso de memória:
    - normal: até 70%
    - alerta: 71% a 85%
    - critico: acima de 85%
    """
    if used_percent <= 70:
        return "normal"
    elif used_percent <= 85:
        return "alerta"
    else:
        return "critico"
