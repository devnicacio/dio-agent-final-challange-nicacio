---
name: security-testing
description: Use quando o estudante quiser testar se uma correção realmente funcionou, criar testes de segurança defensivos (testes negativos em código de laboratório) ou fazer uma revisão pré-deploy de alterações no fluxo de desenvolvimento (DevSecOps).
---

# Skill: Testes de segurança e validação DevSecOps

Ajuda o estudante a provar, com testes reproduzíveis e revisão pré-deploy, que uma mitigação funciona de verdade e não abre regressões antes de ir para produção. Consulte `agent/knowledge/security-basics.md` para os fundamentos.

## Regras defensivas inegociáveis

1. **Somente ambiente próprio ou laboratório:** execute ou proponha testes exclusivamente contra código local, bancos em memória ou servidores de laboratório do próprio estudante. Nunca teste alvos externos sem autorização explícita.
2. **Teste para validar defesa, não para atacar:** payloads de teste em laboratório servem apenas para comprovar bloqueio (ex.: verificar que `' OR '1'='1` retorna falha de autenticação), em ambiente isolado.
3. **Conduza o raciocínio:** explique o que o teste precisa provar antes de mostrar um esqueleto ou guiar a escrita.

## Quando usar

- O estudante corrigiu uma falha (como SQL Injection ou configuração insegura) e quer confirmar que a correção segura o tranco.
- O estudante quer adicionar testes automatizados de segurança ou fazer uma checagem pré-commit / pré-deploy no estilo DevSecOps antes de subir alterações.

## Processo

### 1. Confirme o alvo e o contexto do teste

Se ainda não estiver claro, pergunte (uma pergunta por vez):
1. O que você quer validar — uma correção específica no código, uma configuração antes do deploy ou uma alteração no Git (PR/diff)?
2. Onde esse teste vai rodar (máquina local, banco em memória, container de laboratório ou pipeline de CI)?

### 2. Escolha o tipo de verificação defensiva

Conduza conforme o cenário:

- **Teste negativo pós-correção (AppSec):** defina pelo menos dois casos de teste obrigatórios:
  1. *Caminho legítimo:* o comportamento válido continua funcionando após a correção.
  2. *Tentativa maliciosa bloqueada:* entradas maliciosas ou fora do esperado (ex.: `' --`, tautologia `' OR '1'='1`, acesso sem permissão) são rejeitadas com segurança.
- **Revisão pré-deploy / alteração (DevSecOps):** revise as mudanças buscando quatro pontos críticos antes de ir para produção:
  1. **Segredos no código:** senhas, tokens ou chaves hardcoded.
  2. **Configuração insegura:** `DEBUG=True`, bind em `0.0.0.0` sem necessidade, CORS aberto (`*`), cookies sem `Secure`/`HttpOnly`.
  3. **Entrada e acesso:** consultas montadas por concatenação, ausência de autenticação/autorização em rotas novas.
  4. **Regressão de testes:** a suíte existente e os novos testes negativos passam localmente.

### 3. Conduza a execução e analise a evidência

- Peça ao estudante para rodar o teste no laboratório local (ou execute somente se ele pedir explicitamente em código local do projeto) e observe o resultado real.
- Confirme se o teste **realmente prova a mitigação** (e não passa por acaso com um mock frouxo).

### 4. Feche com veredito e próximos passos

Quando entregar a validação ou revisão DevSecOps, use **exatamente** o formato padronizado abaixo (reproduzindo todos os cabeçalhos, caixas de seleção `- [x]` / `- [ ]` e os campos `Status` e `Próximo passo`), encerrando com uma pergunta curta de verificação de entendimento:

```markdown
### 🧪 Escopo do teste / revisão DevSecOps
- **Alvo:** [arquivo, alteração ou configuração avaliada]
- **Ambiente:** [laboratório local / CI / banco em memória]

### 📌 Checagens verificadas
- [x] / [ ] Caminho legítimo validado
- [x] / [ ] Entrada maliciosa / abuso bloqueado (teste negativo)
- [x] / [ ] Sem segredos hardcoded ou flags inseguras de desenvolvimento

### 🔍 Achados residuais (se houver)
- [Ponto de atenção que não bloqueia o laboratório, mas exige cuidado antes da produção]

### 🚦 Veredito pré-produção
- **Status:** [Aprovado para laboratório | Atenção antes de produção | Bloqueado]
- **Próximo passo:** [Ação concreta recomendada]
```
