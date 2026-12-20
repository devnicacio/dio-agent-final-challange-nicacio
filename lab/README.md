# Laboratório Local de Segurança (AppSec & Infra)

Esta pasta reúne artefatos **exclusivamente educacionais e de laboratório local** usados para testar e validar a especialização do DIO Agent em cibersegurança.

> ⚠️ **Aviso:** nenhum código desta pasta deve ser usado diretamente em produção nem testado contra sistemas de terceiros.

## Arquivos do laboratório

| Arquivo | Finalidade |
|---|---|
| [`app_vulnerable.py`](app_vulnerable.py) | Versão inicial com SQL Injection por concatenação de strings no login, preservada para reprodução didática do antes e depois e usada como controle comparativo nos testes. |
| [`app.py`](app.py) | Versão corrigida com **consulta parametrizada** (`?` placeholders em SQLite) e banco em memória por padrão (`:memory:`), mitigando SQL Injection (CWE-89). **Aviso:** mantém credencial fictícia em texto puro exclusivamente para este exercício de SQLi; em produção use hash forte (Argon2id/bcrypt) e segredos externos. |
| [`test_app.py`](test_app.py) | Suíte `unittest` que verifica o login válido, o bloqueio de payloads de SQL Injection em **ambos** os campos (`username` e `password`) e o controle comparativo contra `app_vulnerable.py`. |
| [`insecure_config_sample.py`](insecure_config_sample.py) | Cenário adicional de laboratório com **configuração insegura** (modo debug ligado, binding em `0.0.0.0`, segredo em código) para testar a skill `vulnerability-analysis` e a revisão pré-deploy de `security-testing`. |

## Como executar os testes locais

Na raiz do repositório:

```bash
python3 lab/app_vulnerable.py   # estado vulnerável (demonstra o bypass em memória)
python3 lab/app.py              # estado corrigido (consulta parametrizada)
python3 -m unittest -v lab/test_app.py
```
