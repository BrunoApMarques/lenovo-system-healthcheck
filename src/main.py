import json
from datetime import datetime
from pathlib import Path

from cpu_monitor import get_cpu_usage, classify_cpu_usage
from memory_monitor import get_memory_status, classify_memory
from network_monitor import ping_host, classify_network
from process_monitor import check_critical_processes, classify_process_status

BASE_DIR = Path(__file__).resolve().parent.parent
LOGS_DIR = BASE_DIR / "logs"
REPORTS_DIR = BASE_DIR / "reports"


def log(message: str, level: str = "INFO"):
    LOGS_DIR.mkdir(exist_ok=True)
    log_path = LOGS_DIR / "system.log"

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    line = f"[{timestamp}] [{level}] {message}"

    print(line)
    with log_path.open("a", encoding="utf-8") as f:
        f.write(line + "\n")


def main():
    summary = {
        "cpu": {},
        "memory": {},
        "network": {},
        "process": {},
        "generated_at": datetime.now().isoformat(timespec="seconds"),
    }

    # CPU
    cpu_usage = get_cpu_usage()
    cpu_status = classify_cpu_usage(cpu_usage)
    summary["cpu"] = {"usage_percent": cpu_usage, "status": cpu_status}
    log(f"CPU em {cpu_usage}% - status: {cpu_status.upper()}", level=cpu_status.upper())

    # Memória
    mem_info = get_memory_status()
    mem_status = classify_memory(mem_info["percent"])
    summary["memory"] = {
        "used_percent": mem_info["percent"],
        "status": mem_status,
    }
    log(
        f"Memória usada {mem_info['percent']}% - status: {mem_status.upper()}",
        level=mem_status.upper(),
    )

    # Rede
    is_up = ping_host()
    net_status = classify_network(is_up)
    summary["network"] = {"reachable": is_up, "status": net_status}
    log(
        f"Rede {'OK' if is_up else 'sem resposta'} - status: {net_status.upper()}",
        level=net_status.upper(),
    )

    # Processos
    found, missing = check_critical_processes()
    proc_status = classify_process_status(missing)
    summary["process"] = {
        "found": found,
        "missing": missing,
        "status": proc_status,
    }
    log(
        f"Processos críticos OK: {found} | Faltando: {missing} - status: {proc_status.upper()}",
        level=proc_status.upper(),
    )

    # Relatório
    REPORTS_DIR.mkdir(exist_ok=True)
    report_path = REPORTS_DIR / "health_report.json"
    with report_path.open("w", encoding="utf-8") as f:
        json.dump(summary, f, indent=4, ensure_ascii=False)

    print("\n📊 Resumo final do HealthCheck:")
    print(json.dumps(summary, indent=4, ensure_ascii=False))


if __name__ == "__main__":
    main()
