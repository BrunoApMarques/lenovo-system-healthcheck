# 🛠️ Lenovo System HealthCheck

Projeto em Python que simula um **monitor de saúde do sistema**, inspirado em atividades reais de manutenção e diagnóstico em ambientes(servidores, estações de trabalho e dispositivos embarcados).

O sistema verifica:

- Uso de CPU
- Uso de memória
- Saúde básica da rede
- Processos importantes
- Gera logs
- Cria um relatório final em JSON

---

## 🎯 Objetivo do Projeto

Demonstrar, de forma prática:

- Conhecimento básico em Python
- Scripts de manutenção (Bash)
- Conceitos de redes e servidores
- Estruturas de dados e lógica
- Noções do ciclo de desenvolvimento de software
- Uso de GIT e versionamento
- Boas práticas de organização de projeto

---

## 🏗️ Arquitetura

```text
lenovo-system-healthcheck/
│
├── src/
│   ├── cpu_monitor.py         # Monitora uso de CPU
│   ├── memory_monitor.py      # Monitora uso de memória
│   ├── network_monitor.py     # Faz checagens simples de rede
│   ├── process_monitor.py     # Verifica processos importantes
│   └── main.py                # Orquestra as verificações e gera relatório
│
├── logs/
│   └── system.log             # Logs de execução
│
├── reports/
│   └── health_report.json     # Relatório final de saúde do sistema
│
├── scripts/
│   └── cleanup_logs.sh        # Script Bash para limpeza de logs
│
└── README.md

🚀 Como Executar

1) Clonar o repositório
git clone https://github.com/BrunoApMarques/lenovo-system-healthcheck.git
cd lenovo-system-healthcheck

2) Criar e ativar um ambiente virtual (opcional, mas recomendado)
python -m venv venv
source venv/Scripts/activate  # Windows (Git Bash)
# ou:
# source venv/bin/activate    # Linux/Mac

3) Instalar dependências
pip install psutil

4) Executar o HealthCheck
python src/main.py


O script irá:

Rodar as checagens de CPU, memória, rede e processos

Gerar logs em logs/system.log

Criar o relatório reports/health_report.json

Exibir um resumo no console