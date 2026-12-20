# Evidências de Execução no Hermes

Esta pasta reúne as transcrições reais e os registros visuais (capturas de terminal das sessões no **Hermes**) executados na raiz do repositório.

| Evidência | Descrição | Transcrição | Print |
|---|---|---|---|
| **01 — AppSec (`lab/app.py`)** | Análise inicial da falha de SQL Injection (CWE-89 + MITRE ATT&CK `T1190`), correção parametrizada e nova varredura de validação | [01-analise-app-py.md](01-analise-app-py.md) | [print-01-analise-app-py.png](print-01-analise-app-py.png) |
| **02 — Comparação (Ubuntu Lab)** | Mesma pergunta feita ao chat genérico (`--ignore-rules`) vs DIO Agent especializado (contexto antes de comandos) | [02-comparacao-ubuntu-contexto.md](02-comparacao-ubuntu-contexto.md) | [print-02-comparacao-ubuntu.png](print-02-comparacao-ubuntu.png) |
| **03 — Ubuntu completo & Config insegura** | Continuação após confirmar o contexto da VM e análise padronizada (CIA + Impacto/Probabilidade/Severidade) + bloqueio pré-deploy em `lab/insecure_config_sample.py` | [03-cenario-ubuntu-e-config-insegura.md](03-cenario-ubuntu-e-config-insegura.md) | [print-03-config-devsecops.png](print-03-config-devsecops.png) |
| **04 — Testes negativos (`security-testing`)** | Validação da suíte de 10 testes (`username`, `password` e controle comparativo) no formato padronizado da skill `security-testing` | [04-testes-negativos-devsecops.md](04-testes-negativos-devsecops.md) | [print-04-testes-devsecops.png](print-04-testes-devsecops.png) |
