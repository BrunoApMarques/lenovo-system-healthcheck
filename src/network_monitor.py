import subprocess


def ping_host(host: str = "8.8.8.8") -> bool:
    """
    Faz um ping simples para verificar se há conectividade básica.
    Retorna True se o host respondeu, False caso contrário.
    """
    cmd = ["ping", "-n", "1", host]  # -n (Windows) | -c (Linux)
    try:
        result = subprocess.run(
            cmd,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            check=False,
        )
        return result.returncode == 0
    except Exception:
        return False


def classify_network(is_up: bool) -> str:
    """
    Classifica o estado de rede:
    - normal: host responde
    - critico: sem resposta
    """
    return "normal" if is_up else "critico"
