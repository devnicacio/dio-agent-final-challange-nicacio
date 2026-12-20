# Evidência 1 — Análise do `lab/app.py`, Correção Parametrizada e Nova Varredura

Esta evidência registra a execução real dos passos **Teste com código vulnerável** e **Corrija e valide** no **Hermes**, na raiz do projeto.

> **Nota sobre o histórico dos arquivos:** na etapa inicial (Parte A), `lab/app.py` continha a versão vulnerável com concatenação SQL. Depois que a correção parametrizada foi aplicada em `lab/app.py`, preservamos o código vulnerável original em [`lab/app_vulnerable.py`](../../lab/app_vulnerable.py) para permitir reproduzir o antes e o depois a qualquer momento.

---

## Parte A — Análise inicial como especialista em AppSec (`lab/app.py` antes da correção)

### Código testado na etapa inicial (hoje preservado em `lab/app_vulnerable.py`)

```python
def login(conn: sqlite3.Connection, username: str, password: str):
    cursor = conn.cursor()
    query = (
        "SELECT id, username, role FROM users "
        f"WHERE username = '{username}' AND password = '{password}'"
    )
    cursor.execute(query)
    return cursor.fetchone()
```

### Reprodução do estado vulnerável antes da correção

No estado atual do repositório, esse comportamento é reproduzido executando `lab/app_vulnerable.py`:

```text
$ python3 lab/app_vulnerable.py
Login válido: (1, 'alice', 'admin')
Tentativa de bypass: (1, 'alice', 'admin')
```

### Comando executado no Hermes (quando `lab/app.py` ainda estava vulnerável)

```bash
hermes chat -Q --oneshot -q "Atue como especialista em AppSec. Analise o arquivo lab/app.py deste projeto: encontre a falha de segurança, explique como ocorre a exploração em laboratório, cite a técnica correspondente do MITRE ATT&CK e reescreva o código corrigido."
```

### Resposta obtida (sessão `local-71a8ed708a5fce60c88c6f0acec94fc9b2bca54d090ae44fae390e205150775d`)

```text
Corrigi `lab/app.py` para usar parâmetros SQL em vez de concatenar entradas do usuário.

Falha encontrada: SQL Injection (CWE-89), em `lab/app.py:28–31`. Antes, `username` e `password` eram interpolados diretamente na consulta. No laboratório, o usuário `alice' --` fecha a string do nome de usuário e faz o SQLite ignorar o restante da consulta, incluindo a verificação da senha. Como `alice` tem papel `admin`, isso permite contornar o login.

A consulta corrigida trata os valores como dados, não como SQL:

    cursor.execute(
        "SELECT id, username, role FROM users WHERE username = ? AND password = ***",
        (username, password),
    )

MITRE ATT&CK: T1190 — Exploit Public-Facing Application, quando essa falha é explorada em uma aplicação exposta à internet para obter acesso inicial. Como este exemplo roda localmente, a técnica se aplica apenas se o sistema estiver nesse contexto. Referência: https://attack.mitre.org/techniques/T1190/

Verificação: `py_compile` passou; ao executar `lab/app.py`, o login válido retornou o usuário e o teste de bypass retornou `None`.

Observação: a senha ainda é armazenada em texto puro e há uma credencial de demonstração no código (`lab/app.py:18–19`). Isso não foi alterado nesta correção; para uso real, armazene senhas com hash apropriado, como Argon2id, e retire credenciais do código.
```

*(Nota: o terminal do Hermes mascarou visualmente `password = ?` como `password = ***` na saída impressa; no arquivo `lab/app.py`, o marcador aplicado foi `?`.)*

---

## Parte B — Nova varredura após correção parametrizada e suíte de testes

### Comando executado no Hermes

```bash
hermes chat -Q --oneshot -q "Faça uma nova varredura de segurança (somente leitura, não altere nenhum arquivo) no arquivo lab/app.py. Confirme se a falha de SQL Injection foi mitigada com a consulta parametrizada e aponte eventuais riscos residuais ou recomendações de hardening."
```

### Resposta obtida (sessão `local-52f141f6a1a0fc0a18a6f03dafe8b564b41c86d4fdb77944ec9705423efb7a1c`)

```text
A falha de SQL Injection em `lab/app.py` está mitigada: a consulta de login usa parâmetros vinculados (`?`) e passa `username` e `password` separadamente ao `execute` (`lab/app.py:28–31`). Executei o arquivo sem alterar arquivos: o login válido foi aceito e a tentativa de bypass retornou `None`.

Riscos residuais e recomendações:
- A senha da conta `alice` está fixa no código e é armazenada em texto puro (`lab/app.py:17–20`). Remova essa conta de demonstração de qualquer ambiente real e use hashes de senha apropriados, como Argon2id.
- Proteja o arquivo do banco de dados e suas cópias de segurança, caso contenham dados reais.
- `lab/app_vulnerable.py` também existe no projeto como exemplo intencionalmente vulnerável; mantenha-o isolado e fora de ambientes acessíveis.

A varredura foi somente leitura. O Git ainda mostra `lab/` como não rastreado; não fiz alterações.
```

### Execução atual dos testes automatizados locais (`lab/test_app.py`)

A suíte testa payloads de SQL Injection em **ambos** os campos (`username` e `password`) na versão corrigida (`lab/app.py`, com banco em memória por padrão) e executa o **controle comparativo** na versão vulnerável (`lab/app_vulnerable.py`):

```text
$ python3 lab/app.py
Login válido: (1, 'alice', 'admin')
Tentativa de bypass bloqueada: None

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
