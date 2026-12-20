# Skill: Testes de Segurança e Validação DevSecOps (`security-testing`)

Skill criada como **evolução escolhida** para o desafio: complementa a [`vulnerability-analysis`](../vulnerability-analysis/README.md) levando a segurança para o fluxo contínuo de desenvolvimento (DevSecOps) e para a validação prática com testes negativos.

## Por que ela existe

Encontrar uma vulnerabilidade é só metade do caminho. Na prática profissional, é preciso:

1. **Provar que a correção funcionou** (sem quebrar o comportamento legítimo);
2. **Automatizar testes negativos** (ex.: garantir que payloads de SQL Injection continuem bloqueados em futuras mudanças);
3. **Revisar alterações antes da produção** (detectar segredos hardcoded, `DEBUG=True`, CORS aberto ou exposição de rede antes do deploy).

## Arquivos relacionados

- Guia de execução do agente: [`SKILL.md`](SKILL.md)
- Base de conhecimento utilizada: [`agent/knowledge/security-basics.md`](../../agent/knowledge/security-basics.md)
- Laboratório com testes automatizados: [`lab/test_app.py`](../../lab/test_app.py) e [`lab/insecure_config_sample.py`](../../lab/insecure_config_sample.py)

## Quando o agente ativa esta skill

- *"Corrigi meu login com consulta parametrizada. Como testo para provar que o SQL Injection foi bloqueado?"*
- *"Faça uma revisão DevSecOps desse arquivo de configuração antes de eu subir para produção."*
- *"Quero adicionar testes de segurança automatizados no meu projeto da DIO."*
