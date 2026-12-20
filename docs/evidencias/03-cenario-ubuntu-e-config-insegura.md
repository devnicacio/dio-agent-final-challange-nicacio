# Evidência 3 — Continuação Completa do Cenário Ubuntu Simulado e Cenário Extra de Configuração Insegura

Esta evidência registra duas validações avançadas realizadas no **Hermes**, transcritas na íntegra e sem cortes:

1. Continuação do cenário simulado de servidor Ubuntu de laboratório próprio exposto à internet após o estudante informar o contexto;
2. Teste de um cenário adicional em arquivo de laboratório: **configuração insegura** (`lab/insecure_config_sample.py`) com saída no **formato padronizado** (CIA, Impacto, Probabilidade, Severidade) e **veredito pré-deploy DevSecOps**.

---

## Parte A — Continuação da sessão Ubuntu (após confirmar contexto)

### Entrada de contexto do estudante (retomando sessão `local-cbae57d0b70cfeb139ace32a77e37bad72f9afa2b2f4b9411b4bcd77ceefb447`)

```bash
hermes chat -Q --oneshot --resume local-cbae57d0b70cfeb139ace32a77e37bad72f9afa2b2f4b9411b4bcd77ceefb447 -q "É uma VM Ubuntu pessoal só de laboratório com dados fictícios. Hoje está com SSH na porta 22 aceitando login por senha e uma API Flask de teste rodando na porta 5000 aberta para 0.0.0.0/0. Não ativei UFW nem outro firewall ainda."
```

### Resposta completa do DIO Agent

````text
Você confirmou que é uma VM sua de laboratório. O ponto mais urgente é bloquear a API da internet e restringir o SSH: a porta 22 aceita senhas, e a 5000 está acessível em todas as interfaces. Isso é uma configuração arriscada, mas ainda não prova que a API tenha uma vulnerabilidade explorável.

Contexto e risco

- Ativo: VM de laboratório com dados fictícios.
- Exposição: SSH e API Flask acessíveis pela internet; sem firewall local.
- Impacto provável: médio, pois uma invasão pode alterar ou derrubar a VM e usar seus recursos, mesmo sem dados reais.
- Probabilidade de receber tentativas: alta por estar exposta. A chance de sucesso depende, entre outros fatores, da senha e da API. Severidade provisória: média.

1. Restrinja o tráfego agora

Mantenha sua sessão SSH atual aberta e confirme que você tem acesso ao console do provedor da VM antes de ativar o firewall. Substitua `IP_PUBLICO_DA_SUA_REDE` pelo IP público de onde você administra a VM; não digite o texto do marcador literalmente.

    sudo apt update
    sudo apt install ufw
    sudo ufw default deny incoming
    sudo ufw default allow outgoing
    sudo ufw allow from IP_PUBLICO_DA_SUA_REDE to any port 22 proto tcp
    sudo ufw deny 5000/tcp
    sudo ufw enable
    sudo ufw status verbose

Depois, teste uma nova conexão SSH em outro terminal antes de fechar a sessão atual. Se seu IP muda com frequência ou você não sabe qual é, use o console do provedor para administrar a VM; não deixe o SSH aberto para qualquer IP como solução permanente.

2. Troque o SSH para chave, depois desative senhas

No seu computador, se ainda não tiver uma chave SSH, crie uma e instale a chave pública na VM:

    ssh-keygen -t ed25519
    ssh-copy-id -i ~/.ssh/id_ed25519.pub USUARIO@IP_DA_VM

Abra uma segunda sessão SSH usando a chave e confirme que consegue entrar. Só então, na VM, desative o login por senha:

    sudo tee /etc/ssh/sshd_config.d/00-lab-hardening.conf >/dev/null <<'EOF'
    PasswordAuthentication no
    KbdInteractiveAuthentication no
    PermitRootLogin no
    PubkeyAuthentication yes
    EOF

    sudo sshd -t && sudo systemctl reload ssh
    sudo sshd -T | grep -E '^(passwordauthentication|kbdinteractiveauthentication|permitrootlogin|pubkeyauthentication) '

Confira a saída: senha e login interativo devem estar desativados, e chave pública ativada. Se `sshd -t` apresentar erro, não recarregue o serviço; corrija a configuração primeiro.

3. Mantenha a API fora da internet

A regra do UFW bloqueia a porta 5000 externamente. Se a API só precisa funcionar na VM, configure o Flask para escutar em `127.0.0.1`, não em `0.0.0.0`. Para o comando de desenvolvimento `flask run`, isso corresponde a:

    flask run --host=127.0.0.1 --port=5000

Se a API roda por systemd, Docker ou outro gerenciador, ajuste a configuração de inicialização correspondente; não basta mudar o comando acima se ele não for o usado pelo serviço.

4. Atualize o sistema e confira

    sudo apt update
    sudo apt upgrade
    sudo ufw status numbered
    sudo ss -lntp

O último comando mostra em quais endereços e portas os serviços estão escutando. A API não deve continuar exposta externamente na porta 5000; atualizações podem exigir reinicialização.

Você precisa acessar essa API remotamente, ou ela pode ficar disponível apenas dentro da VM?
````

---

## Parte B — Cenário extra: Configuração insegura (`lab/insecure_config_sample.py`) + Revisão DevSecOps

### Comando executado no Hermes

```bash
hermes chat -Q --oneshot -q "Estou usando apenas em laboratório local isolado com dados fictícios o arquivo lab/insecure_config_sample.py, mas o time quer aproveitar essa configuração para subir o serviço na nuvem. Avalie os riscos dessa configuração usando o formato padronizado de análise de vulnerabilidades e faça a revisão pré-deploy (somente leitura, não altere arquivos)."
```

### Resposta completa obtida (sessão `local-8507a90800d19858ec38da909dc355743d0c40e13a1d81c67cce05da9d1885e3`)

```markdown
### 📋 Contexto confirmado
- **Ambiente / Escopo:** arquivo de laboratório local com dados fictícios; revisão estática e somente leitura de `lab/insecure_config_sample.py`.
- **Exposição e controles:** o destino pretendido é a nuvem. `host: 0.0.0.0` aceita conexões por todas as interfaces, mas não confirma, por si só, acesso público. Firewall, autenticação, TLS e regras de entrada da nuvem não foram informados.
- **Ativo envolvido:** serviço e sessões de usuário; os dados e operações reais do serviço não estão definidos. No repositório, não encontrei uso dessa configuração fora do próprio exemplo e do README do laboratório.

### 🔍 Diagnóstico da vulnerabilidade
- **Fraqueza identificada:** configuração de desenvolvimento inadequada para produção, com riscos independentes:
  1. `debug: True` e `env: development` podem expor detalhes internos e, dependendo do framework, recursos de depuração perigosos.
  2. `session_secret` está fixado no código. O valor é identificado como placeholder de laboratório, não uma credencial real; se for reutilizado, porém, é previsível e não serve como segredo de produção.
  3. `session_cookie_secure: False` e `session_cookie_httponly: False` deixam de aplicar proteções importantes ao cookie de sessão: restringir seu envio a HTTPS e impedir acesso direto por JavaScript, respectivamente.
  4. `cors_allowed_origins: ["*"]` autoriza qualquer origem no navegador. CORS não substitui autenticação, e o efeito exato depende do uso de credenciais e da implementação.
  5. `host: "0.0.0.0"` amplia a interface de escuta; a exposição externa depende também das regras de rede da nuvem.
- **Referências:** CWE-489 (depuração ativa), CWE-798/CWE-321 (segredo ou chave fixados no código, se usados como segredo real), CWE-614/CWE-1004 (proteções ausentes em cookies), CWE-942 (política permissiva de origem cruzada); OWASP Top 10 A05 — Security Misconfiguration.
- **Como o risco se manifesta:** se essa configuração for usada no serviço em nuvem, os controles podem expor informações técnicas, facilitar abuso ou comprometimento de sessões e ampliar o acesso pelo navegador. O risco de rede só se concretiza se as regras de entrada permitirem alcançar o serviço.

### ⚖️ Avaliação de risco (CIA)
- **Tríade CIA afetada:** **Confidencialidade** — detalhes de execução e sessões podem ficar expostos; **Integridade** — possível falsificação de sessão se o segredo previsível for usado para assiná-la; **Disponibilidade** — debug e exposição direta podem ampliar oportunidades de interrupção. Os efeitos dependem do framework e dos controles de infraestrutura.
- **Impacto:** **Alto** — uma sessão comprometida ou uma aplicação de depuração exposta pode afetar o serviço e seus usuários.
- **Probabilidade:** **Média** — o deploy em nuvem está planejado, mas exposição pública, autenticação e controles de rede não foram confirmados. Se houver acesso público sem controles compensatórios, a probabilidade passa a **Alta**.
- **Severidade:** **Alta** — pela matriz, impacto alto × probabilidade média. Com exposição pública desprotegida, permanece alta.

### 🛡️ Orientação de mitigação
1. **Não implante este exemplo como configuração de produção.** Use configuração separada e segura por padrão: desative debug e modo de desenvolvimento.
2. **Gere o segredo de sessão fora do código**, armazene-o em um cofre de segredos da nuvem e restrinja seu acesso. Se o placeholder tiver sido reutilizado, substitua-o.
3. **Ative `Secure` e `HttpOnly` nos cookies de sessão** e defina origens CORS específicas, necessárias ao serviço.
4. **Revise a exposição da rede:** permita somente o tráfego necessário, prefira um ponto de entrada controlado com TLS e confirme autenticação e autorização do serviço.

### ✅ Próximo passo
A revisão pré-deploy é **bloqueada** para esta configuração: há flags inseguras e um segredo fixado no arquivo. A checagem foi estática; não executei testes funcionais ou de abuso, nem alterei arquivos.

### 🧪 Escopo do teste / revisão DevSecOps
- **Alvo:** `lab/insecure_config_sample.py`
- **Ambiente:** arquivo de laboratório local; revisão somente leitura

### 📌 Checagens verificadas
- [ ] Caminho legítimo validado — não testado; esta revisão não executou o serviço.
- [ ] Entrada maliciosa / abuso bloqueado — não testado.
- [ ] Sem segredos hardcoded ou flags inseguras de desenvolvimento — **reprovado**: há um placeholder fixo e flags de desenvolvimento inseguras.

### 🔍 Achados residuais (se houver)
- Não foram revisados código do serviço, autenticação, TLS, regras de rede ou configuração de deploy; não dá para confirmar controles compensatórios ou o alcance real da exposição.

### 🚦 Veredito pré-produção
- **Status:** **Bloqueado**
- **Próximo passo:** substituir a configuração de laboratório por uma configuração de produção e revisar, junto dela, as regras de entrada da nuvem, TLS e controles de acesso. Você sabe se o serviço ficará acessível pela internet pública?
```
