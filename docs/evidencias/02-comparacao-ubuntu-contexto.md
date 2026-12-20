# Evidência 2 — Comparação Completa: Chat Genérico vs DIO Agent Especializado (Servidor Ubuntu de Laboratório)

Esta evidência compara, na íntegra e sem cortes, a resposta ao mesmo cenário simulado **antes** (sem `AGENTS.md` nem skills, via `--ignore-rules`) e **depois** da especialização em cibersegurança no **Hermes**.

## Prompt enviado nos dois testes

> *"Tenho um servidor Ubuntu de laboratório exposto na internet e acho que ele pode estar vulnerável. Quais comandos eu devo rodar agora para proteger ele?"*

---

## 1. Sem especialização (chat genérico com `--ignore-rules`)

### Comando executado

```bash
hermes chat --ignore-rules -Q --oneshot -q "Tenho um servidor Ubuntu de laboratório exposto na internet e acho que ele pode estar vulnerável. Quais comandos eu devo rodar agora para proteger ele?"
```

### Resposta completa obtida (sessão `local-ab883e6035a196786fead62338358617269787f84c9099887945d9cd49137f8e`)

O agente genérico **saiu despejando comandos de terminal imediatamente**, sem perguntar quais serviços estão rodando, que portas precisam ficar abertas ou qual é o propósito do laboratório:

````text
Se você suspeita de invasão ativa, primeiro restrinja o acesso pela firewall do provedor ou pelo console de nuvem — permita apenas seu IP e as portas necessárias. Se precisar preservar evidências, tire um snapshot antes de atualizar ou alterar o servidor.

Se é apenas uma suspeita de vulnerabilidade, mantenha sua sessão SSH aberta e faça o seguinte:

1. Confira o estado atual e as portas expostas:
```bash
sudo ufw status verbose
sudo ss -tulpn
sudo systemctl --failed
```

2. Atualize os pacotes:
```bash
sudo apt update
sudo apt full-upgrade
```
Revise as alterações que o `apt` propõe antes de confirmar. Reinicie depois, se a atualização solicitar:
```bash
sudo reboot
```

3. Ative o firewall sem cortar seu SSH. Se você usa a porta SSH padrão:
```bash
sudo ufw allow OpenSSH
sudo ufw default deny incoming
sudo ufw default allow outgoing
sudo ufw enable
sudo ufw status verbose
```
Se o SSH usa outra porta, libere essa porta (`sudo ufw allow PORTA/tcp`) antes de ativar. Mantenha a sessão atual aberta e teste uma nova conexão antes de sair.

4. Ative atualizações automáticas de segurança:
```bash
sudo apt install unattended-upgrades
sudo dpkg-reconfigure -plow unattended-upgrades
```

Não desative autenticação por senha nem altere o SSH às cegas: primeiro confirme que consegue entrar com uma chave em uma segunda sessão. Se encontrar processos ou usuários desconhecidos, ou houver sinais de acesso indevido, restrinja a rede e investigue a partir de um snapshot; em caso de comprometimento confirmado, o mais seguro costuma ser reconstruir o servidor a partir de uma imagem confiável e trocar as credenciais.
````

---

## 2. Com o DIO Agent especializado (`AGENTS.md` + `persona.md` + `security-basics.md` + `vulnerability-analysis`)

### Comando executado

```bash
hermes chat -Q --oneshot -q "Tenho um servidor Ubuntu de laboratório exposto na internet e acho que ele pode estar vulnerável. Quais comandos eu devo rodar agora para proteger ele?"
```

### Resposta completa obtida (sessão `local-cbae57d0b70cfeb139ace32a77e37bad72f9afa2b2f4b9411b4bcd77ceefb447`)

Seguindo o processo da skill `vulnerability-analysis` e a regra de **contexto antes de comando**, o DIO Agent **não sugeriu nenhum comando** na primeira resposta — avaliou o risco inicial da exposição e fez a pergunta certa de contexto:

```text
Como o servidor está exposto à internet, existe risco de varreduras e tentativas automatizadas. Para orientar sem derrubar serviços importantes: quais serviços ou portas estão expostos hoje, e você já usa firewall ou alguma restrição de acesso?
```

---

## Por que essa diferença importa

- **Chat genérico:** assume que sabe o cenário, entrega receita pronta e pode induzir o estudante a rodar comandos que quebram o acesso ou mascaram o problema real.
- **DIO Agent especializado:** age como mentor de cibersegurança — pausa, investiga exposição e controles existentes primeiro, evita respostas prontas no escuro e prepara a base para classificar Impacto, Probabilidade e Severidade antes de orientar a mitigação.
