import psutil


def get_cpu_usage():
    """
    Retorna o uso atual de CPU em porcentagem.
    """
    return psutil.cpu_percent(interval=1)


def classify_cpu_usage(usage: float) -> str:
    """
    Classifica o uso de CPU em níveis:
    - normal: até 70%
    - alerta: 71% a 85%
    - critico: acima de 85%
    """
    if usage <= 70:
        return "normal"
    elif usage <= 85:
        return "alerta"
    else:
        return "critico"
