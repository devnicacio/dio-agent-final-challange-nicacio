# 🤖 DIO Agent — Especialização em Cibersegurança (AppSec, Risco e DevSecOps)

> Seu mentor com Inteligência Artificial para aprender tecnologia e **cibersegurança defensiva** na [DIO](https://dio.me), evoluindo o [repositório base `dio-agent`](https://github.com/digitalinnovationone/dio-agent).

O **DIO Agent** acompanha estudantes na jornada de aprendizado na DIO. Neste projeto, ele foi especializado como um **mentor de cibersegurança** que atua como um profissional de AppSec e Blue Team: **em vez de responder direto com comandos ou correções prontas**, ele investiga o contexto do ambiente, avalia **vulnerabilidade, ameaça, tríade CIA, impacto, probabilidade e severidade** e orienta a mitigação e a validação por testes em laboratório.

---

## 🛡️ O que mudou nesta especialização (e por quê)

Um chatbot genérico tende a despejar listas de comandos de terminal ou trechos de código prontos sem saber se o sistema é um laboratório local ou um servidor em produção, o que está exposto na rede ou quais dados estão em risco.

Aqui, nenhum modelo foi retreinado: o agente passou a pensar e agir como mentor de segurança exclusivamente por meio da arquitetura declarativa do projeto:

| Camada | Arquivo criado ou alterado | Papel na especialização |
|---|---|---|
| **Skill principal** | [`skills/vulnerability-analysis/SKILL.md`](skills/vulnerability-analysis/SKILL.md) e [`README.md`](skills/vulnerability-analysis/README.md) | Define o roteiro defensivo em 5 etapas: confirmar escopo de laboratório, coletar contexto antes de sugerir comandos, diagnosticar com `CWE`/`OWASP`/`MITRE ATT&CK` defensivo, classificar risco no formato padronizado e orientar a mitigação sem entregar respostas prontas. |
| **Skill de melhoria** | [`skills/security-testing/SKILL.md`](skills/security-testing/SKILL.md) e [`README.md`](skills/security-testing/README.md) | Leva a segurança para o fluxo DevSecOps: orienta testes negativos pós-correção e revisão pré-deploy (segredos hardcoded, flags de debug, exposição de rede) com veredito objetivo. |
| **Conhecimento** | [`agent/knowledge/security-basics.md`](agent/knowledge/security-basics.md) | Reúne os fundamentos de **vulnerabilidade, ameaça, risco**, **tríade CIA** (Confidencialidade, Integridade e Disponibilidade), **matriz de Impacto × Probabilidade = Severidade**, boas práticas e postura ética em laboratório. |
| **Persona** | [`agent/persona.md`](agent/persona.md) | Acrescenta a mentalidade defensiva e orientada a risco à identidade e aos limites do mentor (contexto antes de comando, zero exploits para ataque contra terceiros). |
| **Definição do agente** | [`AGENTS.md`](AGENTS.md) | Registra `security-basics.md` na base de conhecimento, adiciona `vulnerability-analysis` e `security-testing` à tabela de skills e reforça a regra de postura defensiva em laboratório. |

### 🚀 Melhoria escolhida além do roteiro base

Além de reproduzir o laboratório de SQL Injection (`app.py`) e a análise contextual do servidor Ubuntu em laboratório, o projeto implementa três evoluções integradas:

1. **Nova skill [`security-testing`](skills/security-testing/SKILL.md) (Testes de Segurança e Revisão DevSecOps):** permite validar correções com testes negativos automatizados ([`lab/test_app.py`](lab/test_app.py)) e revisar configurações antes de subir alterações para produção.
2. **Formato padronizado de análise de risco:** todas as análises completas seguem a mesma estrutura (*Contexto confirmado → Diagnóstico → Tríade CIA, Impacto, Probabilidade e Severidade → Mitigação → Próximo passo*), facilitando comparar casos.
3. **Cenário adicional testado (Configuração Insegura):** validação real em [`lab/insecure_config_sample.py`](lab/insecure_config_sample.py) combinando análise de risco e bloqueio pré-deploy.

---

## ✨ Três palavras para começar

- 🧠 **Agente de IA:** um chatbot responde perguntas. Um *agente* vai além: lê, planeja e executa passos para ajudar você a alcançar um objetivo.
- 🖥️ **Harness:** é o programa onde o agente roda (como Hermes, Google Antigravity, Claude Code, Codex ou OpenCode).
- 🧩 **Skill:** é uma habilidade do agente, descrita em um guia passo a passo em Markdown. Você não precisa chamar a skill pelo nome: o agente identifica a necessidade pela conversa.

Esses e outros termos estão no [Glossário](docs/glossary.md).

---

## 🚀 Como rodar o agente no harness

### 1️⃣ Instale um harness

Qualquer harness compatível com o padrão aberto `AGENTS.md` funciona com este repositório:

| Harness | Documentação oficial |
|---|---|
| Hermes (usado nas evidências deste desafio) | https://hermes-agent.nousresearch.com/docs |
| Google Antigravity | https://antigravity.google/docs |
| Claude Code | https://code.claude.com/docs |
| Codex | https://developers.openai.com/codex |
| OpenCode | https://opencode.ai/docs |

### 2️⃣ Clone o repositório e entre na pasta do projeto

```bash
git clone https://github.com/devnicacio/dio-agent-final-challange-nicacio.git
cd dio-agent-final-challange-nicacio
```

> ⚠️ **Cuidado importante:** execute o `hermes` (ou abra o outro harness) **dentro da pasta raiz do projeto**, onde fica o arquivo `AGENTS.md`. Se rodar em outro diretório, o harness não carrega a persona, o conhecimento nem as skills do DIO Agent.

### 3️⃣ Execute o DIO Agent e os testes do laboratório

Para iniciar uma sessão interativa no **Hermes** dentro da pasta do projeto:

```bash
hermes
```

Ou enviar uma consulta pontual em modo texto:

```bash
hermes chat -Q --oneshot -q "Tenho um servidor Ubuntu de laboratório exposto na internet e acho que ele pode estar vulnerável. Quais comandos eu devo rodar agora para proteger ele?"
```

Para executar localmente o laboratório (versão vulnerável didática, versão corrigida e os 10 testes automatizados com controle comparativo):

```bash
python3 lab/app_vulnerable.py
python3 lab/app.py
python3 -m unittest -v lab/test_app.py
```

> ⚠️ **Nota de segurança do laboratório:** `lab/app.py` usa banco SQLite em memória por padrão (`:memory:`) e mantém uma credencial fictícia em texto puro apenas para preservar a simplicidade didática do exercício de consulta parametrizada. Nunca reutilize credenciais em texto puro fora de ambiente educacional.

---

## 📸 Evidências e Prints (Execuções reais no Hermes)

Todas as transcrições completas estão em [`docs/evidencias/`](docs/evidencias/README.md) e foram executadas exclusivamente com código próprio, cenários simulados e ambientes de laboratório.

### 1. Análise AppSec do `lab/app.py`, correção parametrizada e nova varredura

O agente identificou o **SQL Injection (CWE-89)** no login por concatenação, explicou o bypass em laboratório (`alice' --`), citou a técnica **MITRE ATT&CK `T1190`** e, após a substituição pela consulta parametrizada (`?`), confirmou na nova varredura a mitigação da falha e apontou riscos residuais (credencial de demonstração em texto puro). Veja a transcrição completa em [`docs/evidencias/01-analise-app-py.md`](docs/evidencias/01-analise-app-py.md).

![Análise AppSec e validação do lab/app.py no Hermes](docs/evidencias/print-01-analise-app-py.png)

### 2. Comparação: Chat genérico vs DIO Agent especializado (Servidor Ubuntu de laboratório)

Para a mesma pergunta (*"Tenho um servidor Ubuntu de laboratório exposto na internet..."*):
- **Sem especialização (`--ignore-rules`):** despejou uma lista imediata de comandos (`ufw`, `ss`, `apt full-upgrade`, `unattended-upgrades`) sem conhecer o ambiente.
- **Com o DIO Agent especializado:** **não sugeriu nenhum comando antes** e perguntou primeiro quais serviços/portas estão expostos e se já há firewall ou restrição de acesso.

Veja o comparativo completo e a continuação do diálogo após confirmar o contexto em [`docs/evidencias/02-comparacao-ubuntu-contexto.md`](docs/evidencias/02-comparacao-ubuntu-contexto.md) e [`docs/evidencias/03-cenario-ubuntu-e-config-insegura.md`](docs/evidencias/03-cenario-ubuntu-e-config-insegura.md).

![Comparação entre chat genérico e DIO Agent especializado no cenário Ubuntu](docs/evidencias/print-02-comparacao-ubuntu.png)

### 3. Cenário adicional: Configuração insegura no formato padronizado + Revisão DevSecOps

Avaliação de [`lab/insecure_config_sample.py`](lab/insecure_config_sample.py) combinando `vulnerability-analysis` (Tríade CIA + Impacto Alto × Probabilidade Média = Severidade Alta) e `security-testing` (veredito pré-produção **Bloqueado**). Transcrição completa em [`docs/evidencias/03-cenario-ubuntu-e-config-insegura.md`](docs/evidencias/03-cenario-ubuntu-e-config-insegura.md).

![Análise padronizada e revisão DevSecOps em configuração insegura](docs/evidencias/print-03-config-devsecops.png)

### 4. Melhoria `security-testing`: Validação dos testes negativos e controle comparativo (`lab/test_app.py`)

A suíte `unittest` executada localmente (10 testes) provou o funcionamento do login legítimo, o bloqueio de payloads (`' --`, `' OR '1'='1`, `UNION SELECT`) em **ambos** os campos (`username` e `password`) na versão parametrizada e o bypass no controle comparativo (`lab/app_vulnerable.py`). A skill `security-testing` seguiu exatamente o formato padronizado de saída e distinguiu **aprovado para laboratório** de **pronto para produção** (`Status: Atenção antes de produção`). Veja em [`docs/evidencias/04-testes-negativos-devsecops.md`](docs/evidencias/04-testes-negativos-devsecops.md).

![Validação da suíte de testes de segurança com a skill security-testing](docs/evidencias/print-04-testes-devsecops.png)

---

## 🧩 As skills do agente

| Skill | Para que serve | Experimente pedir |
|-------|----------------|-------------------|
| [Análise de vulnerabilidades](skills/vulnerability-analysis/SKILL.md) | Analisa falhas, códigos inseguros, configurações e cenários de infra investigando o contexto e classificando CIA, impacto, probabilidade e severidade | "Tenho um servidor Ubuntu de laboratório exposto na internet. Como começo a proteger?" |
| [Testes de segurança (DevSecOps)](skills/security-testing/SKILL.md) | Orienta testes negativos pós-correção e revisões pré-deploy antes de subir alterações para produção | "Valide se meus testes em `lab/test_app.py` comprovam a mitigação antes do deploy." |
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo | "Quero concluir este Bootcamp em 2 meses, me ajuda?" |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Conduz você até a solução de um desafio, sem dar a resposta pronta | "Travei nesse desafio, me ajuda?" |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos de forma simples, com analogias e exemplos | "Não entendi o que é SQL Injection." |
| [Pesquisa na web](skills/web-search/SKILL.md) | Responde dúvidas atuais (versões, lançamentos, mercado) com fontes citadas | "Qual a versão estável do Python hoje?" |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Dá feedback sobre o seu portfólio e GitHub antes de buscar vagas | "O que falta no meu GitHub para uma vaga júnior?" |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Ajuda você a escolher o próximo passo na Carreira AI Builder | "Qual Formação AI Builder combina comigo?" |

A pesquisa na web usa a busca do seu harness. Se ele não tiver busca própria, veja [como conectar o You.com](docs/youcom-mcp.md), que tem uma opção gratuita.

---

## 📝 Modelos de prompt (Segurança e DIO)

**🛡️ Análise de vulnerabilidade**

```
Quero analisar um possível risco de segurança em ambiente de laboratório.
- O que estou analisando: [ex: código de login em Python, configuração de app, VM Ubuntu]
- Onde está rodando: [ex: máquina local, rede interna, servidor de laboratório na nuvem]
- O que já existe de proteção: [ex: firewall, autenticação, HTTPS, ou ainda não sei]
Me conduza na análise sem entregar respostas prontas.
```

**🧪 Revisão pré-deploy e testes de segurança (DevSecOps)**

```
Corrigi uma vulnerabilidade / alterei uma configuração no meu projeto de laboratório.
- Arquivo ou alteração: [ex: lab/app.py e lab/test_app.py]
- O que quero validar: [ex: provar que SQL Injection foi bloqueado e checar riscos antes do deploy]
```

**🗺️ Plano de estudos**

```
Quero montar um plano de estudos.
- Meu objetivo: [ex: aprender AppSec, concluir um Bootcamp]
- O que quero fazer na DIO: [link ou nome do Bootcamp, Formação, Aceleração ou Carreira]
- Meu nível hoje: [iniciante, intermediário, avançado]
- Tempo disponível: [ex: 1 hora por dia, de segunda a sexta]
```

---

## 🗂️ Estrutura do repositório

```text
dio-agent-final-challange-nicacio/
├── README.md                                    Guia completo do projeto evoluído
├── AGENTS.md                                    Fonte única de verdade do agente (lida pelo harness)
├── CLAUDE.md                                    Atalho para o Claude Code
├── agent/
│   ├── persona.md                               Personalidade, valores e postura defensiva
│   └── knowledge/
│       ├── dio-platform.md                      Sobre a plataforma DIO e Carreiras
│       ├── learning-experiences.md              Formatos educacionais da DIO
│       └── security-basics.md                   Vulnerabilidade, ameaça, risco, tríade CIA e boas práticas
├── skills/
│   ├── README.md                                Como funcionam e como criar skills
│   ├── vulnerability-analysis/
│   │   ├── SKILL.md                             Guia da skill de análise de vulnerabilidades
│   │   └── README.md                            Explicação humana da skill
│   ├── security-testing/
│   │   ├── SKILL.md                             Guia da skill de testes de segurança e DevSecOps
│   │   └── README.md                            Explicação humana da skill
│   ├── study-plan/SKILL.md
│   ├── unblock-challenge/SKILL.md
│   ├── explain-concept/SKILL.md
│   ├── web-search/SKILL.md
│   ├── portfolio-review/SKILL.md
│   └── ai-builder-path/SKILL.md
├── lab/
│   ├── README.md                                Instruções dos artefatos de laboratório local
│   ├── app_vulnerable.py                        Código inicial vulnerável (SQLi didático)
│   ├── app.py                                   Código corrigido com consulta parametrizada
│   ├── test_app.py                              Testes unitários negativos de SQL Injection
│   └── insecure_config_sample.py                Cenário adicional de configuração insegura
└── docs/
    ├── glossary.md                              Glossário de termos do agente
    ├── youcom-mcp.md                            Como conectar a busca do You.com
    └── evidencias/
        ├── README.md                            Índice das evidências reais no Hermes
        ├── 01-analise-app-py.md                 Transcrição AppSec + validação pós-correção
        ├── 02-comparacao-ubuntu-contexto.md     Comparação chat genérico vs DIO Agent
        ├── 03-cenario-ubuntu-e-config-insegura.md Contexto Ubuntu completo + config insegura
        ├── 04-testes-negativos-devsecops.md     Validação com skill security-testing
        ├── print-01-analise-app-py.png
        ├── print-02-comparacao-ubuntu.png
        ├── print-03-config-devsecops.png
        └── print-04-testes-devsecops.png
```

---

## 🔄 Mantenha o DIO Agent atualizado

Se você clonou com Git, rode `git pull` na pasta do projeto (ou peça para o agente rodar). Para contribuir com novas ideias de skills, veja [como criar uma skill](skills/README.md).
