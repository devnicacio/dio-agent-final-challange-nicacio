# Evidência 4 — Validação com a Skill `security-testing` (Testes Negativos, Controle Comparativo e Formato DevSecOps)

Esta evidência registra a execução da **melhoria escolhida** (`skills/security-testing/SKILL.md`), aplicada sobre a suíte completa de 10 testes em `lab/test_app.py` (incluindo payloads em `username` e `password` + controle comparativo contra `lab/app_vulnerable.py`) no **Hermes**.

---

## Execução local da suíte de testes (`lab/test_app.py`)

```text
$ python3 -m unittest -v lab/test_app.py
test_invalid_password_fails (lab.test_app.TestLabLoginSecurity.test_invalid_password_fails) ... ok
test_sqli_password_comment_payload_is_blocked (lab.test_app.TestLabLoginSecurity.test_sqli_password_comment_payload_is_blocked) ... ok
test_sqli_password_tautology_payload_is_blocked (lab.test_app.TestLabLoginSecurity.test_sqli_password_tautology_payload_is_blocked) ... ok
test_sqli_password_union_payload_is_blocked (lab.test_app.TestLabLoginSecurity.test_sqli_password_union_payload_is_blocked) ... ok
test_sqli_username_comment_bypass_is_blocked (lab.test_app.TestLabLoginSecurity.test_sqli_username_comment_bypass_is_blocked) ... ok
test_sqli_username_tautology_payload_is_blocked (lab.test_app.TestLabLoginSecurity.test_sqli_username_tautology_payload_is_blocked) ... ok
test_sqli_username_union_payload_is_blocked (lab.test_app.TestLabLoginSecurity.test_sqli_username_union_payload_is_blocked) ... ok
test_valid_login_returns_user (lab.test_app.TestLabLoginSecurity.test_valid_login_returns_user) ... ok
test_vulnerable_version_allows_password_tautology_bypass (lab.test_app.TestVulnerableBaselineControl.test_vulnerable_version_allows_password_tautology_bypass) ... ok
test_vulnerable_version_allows_username_comment_bypass (lab.test_app.TestVulnerableBaselineControl.test_vulnerable_version_allows_username_comment_bypass) ... ok

----------------------------------------------------------------------
Ran 10 tests in 0.001s

OK
```

---

## Comando executado no Hermes

```bash
hermes chat -Q --oneshot -q "Use a skill de testes de segurança (security-testing) em modo somente leitura (sem editar arquivos): corrigi lab/app.py com consulta parametrizada e adicionei em lab/test_app.py testes negativos para username e password além do controle comparativo com lab/app_vulnerable.py. Valide a suíte de testes e entregue o veredito exatamente no formato padronizado da skill."
```

## Resposta completa obtida (sessão `local-67954d2d6a884315e8d609f75ca9d9f93f761a3a4f97333fce477d8927f1b435`)

```markdown
### 🧪 Escopo do teste / revisão DevSecOps
- **Alvo:** `lab/app.py`, `lab/test_app.py` e controle comparativo em `lab/app_vulnerable.py`
- **Ambiente:** laboratório local, com banco SQLite em memória

### 📌 Checagens verificadas
- [x] Caminho legítimo validado — login válido passou
- [x] Entrada maliciosa / abuso bloqueado (teste negativo) — payloads em `username` e `password` foram rejeitados; o controle comparativo confirmou bypass na versão vulnerável
- [ ] Sem segredos hardcoded ou flags inseguras de desenvolvimento — há uma credencial demonstrativa em texto puro no código

### 🔍 Achados residuais (se houver)
- A suíte passou: **10 testes, sem falhas**. A credencial fixa é indicada como exclusiva do laboratório; não a use em produção. Antes disso, remova credenciais do código e armazene senhas com hash forte.

### 🚦 Veredito pré-produção
- **Status:** Atenção antes de produção
- **Próximo passo:** manter o código isolado no laboratório e tratar o armazenamento de credenciais antes de qualquer uso em produção.

Ficou claro por que os testes aprovados não tornam a aplicação pronta para produção?
```
