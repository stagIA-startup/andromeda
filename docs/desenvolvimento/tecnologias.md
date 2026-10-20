# Tecnologias

## Confirmado nesta entrega

MkDocs 1.6.1 e Material for MkDocs 9.7.7 estão fixados em `requirements.txt`. Python 3.11 ou superior é a base proposta para executar a documentação em ambiente virtual próprio. As extensões configuradas oferecem Mermaid, abas, blocos de código e sumário.

=== "Visualizar"

    ```bash
    python scripts/docs.py serve --dev-addr 127.0.0.1:8000
    ```

=== "Validar"

    ```bash
    python scripts/docs.py build --strict
    ```

## Candidatos e decisões pendentes da plataforma

Windows Server com AD DS em VM, cliente Windows, GLPI, Zabbix e Docker Compose fazem parte do laboratório solicitado. Versões e compatibilidade ainda não estão validadas.

| Componente | Tecnologia proposta | Estado |
|---|---|---|
| Backend, automação e adaptadores ITSM | FastAPI | Proposta a validar |
| Painel administrativo de supervisão | Next.js | Proposta a validar |
| Banco da plataforma | PostgreSQL | Proposta a validar |
| Fila e workers | Redis e workers de tarefas | Biblioteca e durabilidade a validar |
| Agentes | Python e framework a selecionar | Proposta a validar |
| Infraestrutura | Docker Compose e VMs | Versões e hipervisor a definir |

Essas propostas vêm do briefing e do `orienta.md`. Biblioteca de agentes, modelo de IA, mecanismos de segredos, versões e contratos ainda precisam de escolha. Avaliar integração, controle de autorização, retomada persistente, observabilidade, custos e manutenção antes de registrar uma [decisão arquitetural](../arquitetura/decisoes/index.md).

A stack da plataforma será escolhida para o desenvolvimento próprio da startup. A origem da ideia no TCC não implica reutilização de código ou adoção da stack acadêmica.
