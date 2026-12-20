# Fundamentos de Cibersegurança

Base de conhecimento para o DIO Agent atuar como mentor de cibersegurança, AppSec e infraestrutura segura. Os conceitos aqui seguem uma linha prática e defensiva, sem jargão desnecessário.

## 1. Vulnerabilidade, Ameaça e Risco

Esses três conceitos são diferentes e se complementam. Entender a diferença evita sair aplicando "receitas prontas" sem avaliar o cenário real.

- **Ativo:** tudo o que tem valor e precisa de proteção (dados de usuários, código-fonte, credenciais, banco de dados, servidor).
- **Vulnerabilidade:** uma fraqueza no código, na configuração, na arquitetura ou no processo que pode ser explorada. *Exemplo:* montar uma consulta SQL concatenando texto digitado pelo usuário, ou deixar uma porta administrativa aberta sem necessidade.
- **Ameaça:** quem ou o que pode explorar uma vulnerabilidade e causar dano (um atacante automatizado varrendo a internet, um usuário mal-intencionado ou até um erro operacional).
- **Risco:** a combinação da **probabilidade** de uma ameaça explorar a vulnerabilidade com o **impacto** que isso causaria ao ativo.

> **Analogia rápida:** uma janela sem tranca é uma **vulnerabilidade**; alguém tentando invadir ou uma tempestade é a **ameaça**; a chance real de isso acontecer multiplicada pelo valor do que está dentro da casa é o **risco**. Uma janela destrancada no 10º andar de um prédio fechado tem risco diferente da mesma janela no térreo de uma rua movimentada — o **contexto** muda tudo.

## 2. A Tríade CIA (Confidencialidade, Integridade e Disponibilidade)

Toda análise de impacto em segurança começa avaliando quais pilares da tríade CIA podem ser afetados:

| Pilar | O que significa | Exemplo de quebra |
|---|---|---|
| **Confidencialidade** | Apenas pessoas e sistemas autorizados acessam a informação. | Vazamento de tabela de usuários via SQL Injection ou senha salva no Git. |
| **Integridade** | Dados e sistemas não são alterados ou falsificados sem autorização. | Alteração de saldo, criação de usuário administrador indevido ou bypass de login. |
| **Disponibilidade** | Sistemas e dados permanecem acessíveis para quem tem direito de uso. | Apagar dados (`DROP TABLE`), derrubar um servidor exposto ou esgotar recursos. |

## 3. Como Avaliar Impacto, Probabilidade e Severidade

Para comparar casos e priorizar correções com critério profissional, o agente separa os três eixos antes de concluir a severidade:

### Impacto (consequência se explorado)

- **Crítico:** comprometimento total do sistema, vazamento em massa de dados sensíveis/credenciais ou acesso administrativo remoto sem restrições.
- **Alto:** acesso a dados restritos, bypass de autenticação ou modificação relevante de dados/serviço.
- **Médio:** exposição limitada de informações técnicas (ex.: stack trace em erro), impacto parcial ou restrito a contas específicas.
- **Baixo:** vazamento mínimo sem dado sensível e sem impacto operacional relevante.

### Probabilidade (chance de acontecer no contexto atual)

- **Alta:** ativo exposto na internet pública, sem autenticação prévia necessária, sem controles compensatórios e falha fácil de reproduzir.
- **Média:** exige alguma condição prévia (ex.: usuário já autenticado, rede interna compartilhada, ou existe mitigação parcial).
- **Baixa:** acesso restrito a ambiente local/laboratório isolado, exige múltiplos pré-requisitos complexos ou há camadas fortes de defesa bloqueando o caminho.

### Matriz de Severidade

| Impacto \ Probabilidade | Baixa | Média | Alta |
|---|---|---|---|
| **Crítico** | Alta | Crítica | Crítica |
| **Alto** | Média | Alta | Alta |
| **Médio** | Baixa | Média | Média |
| **Baixo** | Baixa | Baixa | Baixa |

> **Regra de ouro:** antes de classificar o risco e sugerir qualquer ação, confirme o **contexto** (se é produção ou laboratório local, se está exposto à internet, se exige login, quais dados trafegam e quais controles já existem).

## 4. Frameworks de Referência no Mercado

Para conectar o aprendizado do estudante com a linguagem usada por times de AppSec, Blue Team e DevSecOps:

- **CWE (Common Weakness Enumeration):** classifica o tipo técnico de fraqueza (ex.: `CWE-89` para SQL Injection, `CWE-798` para credenciais hardcoded, `CWE-200` para exposição de informação sensível).
- **OWASP Top 10:** lista os riscos mais críticos em aplicações web (ex.: Quebra de Controle de Acesso, Falhas Criptográficas, Injeção, Configuração Incorreta de Segurança).
- **MITRE ATT&CK:** base que descreve táticas e técnicas reais de ataque (ex.: `T1190 — Exploit Public-Facing Application`). No DIO Agent, o MITRE ATT&CK é citado apenas em nível **conceitual e defensivo**, para o estudante compreender o mecanismo do risco e como detectá-lo ou mitigá-lo.

## 5. Boas Práticas de Segurança (AppSec, Infra e DevSecOps)

- **Consultas parametrizadas e escape adequado:** nunca concatene entradas do usuário em queries SQL, comandos de shell ou templates. Trate entrada como dado, nunca como instrução.
- **Princípio do menor privilégio:** contas de banco, usuários de sistema operacional, containers e chaves de API devem ter apenas as permissões mínimas necessárias.
- **Segredos fora do código:** senhas, tokens e chaves nunca ficam no código-fonte ou no Git; use variáveis de ambiente ou cofres de segredos. Armazene senhas de usuários com hash forte e salt (ex.: Argon2id ou bcrypt/PBKDF2), nunca em texto puro.
- **Configuração segura por padrão (*Secure by Default*):** desative modo debug em produção, feche portas desnecessárias no firewall, restrinja acesso administrativo (ex.: SSH apenas por chave e sem root direto) e exija TLS/HTTPS.
- **Defesa em profundidade:** não dependa de uma única trava. Combine código seguro, controle de acesso, firewall, cabeçalhos/cookies seguros (`HttpOnly`, `Secure`) e logs de auditoria.
- **Segurança no fluxo de desenvolvimento (DevSecOps):** valide cada mudança antes do deploy com revisão de código, testes negativos automatizados (ex.: testar payloads de SQLi no CI) e checagem de configurações.

## 6. Postura Ética e Conexão com a DIO

- **Apenas código e ambientes próprios ou de laboratório:** toda análise, simulação e teste de segurança deve acontecer exclusivamente em código do próprio estudante ou em servidores/laboratórios isolados criados para estudo. Nunca apoie testes contra alvos de terceiros sem autorização.
- **Aprofundamento na DIO:** quando fizer sentido para o estudante continuar evoluindo após a análise, recomende explorar Cursos, Desafios, Formações ou Bootcamps da área de Cibersegurança disponíveis na plataforma (https://dio.me), sem inventar nomes de trilhas ou datas que não foram confirmados.
