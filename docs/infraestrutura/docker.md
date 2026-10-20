# Docker e serviços compatíveis

**Proposta:** manter a infraestrutura executável em `pinwheel-lab`. Este repositório não entrega um Compose funcional, pois versões, imagens e código dos serviços ainda precisam ser definidos.

## Organização pretendida

Separar GLPI externo e seu banco compatível; GreenMail para caixas sintéticas coletadas pelo GLPI; Zabbix e seus componentes; backend, fila, workers e banco da plataforma quando existirem. Cada grupo deve ter rede e persistência explícitas. Publicar apenas portas necessárias ao acesso de laboratório.

Imagens devem ter versões fixadas e compatibilidade revisada. Segredos não ficam no arquivo Compose, no Git ou nos prompts. Usar referências ou mecanismo de segredos aprovado; arquivos locais com valores devem ser ignorados.

## Critérios para aceitar o futuro Compose

- Configuração validada com `docker compose config`, sem expor segredos na evidência.
- Serviços sobem com verificações de saúde e dependências documentadas.
- Reinício preserva dados e permite recuperar uma tarefa interrompida.
- Backup e restauração reproduzidos em ambiente separado.
- Acesso ao AD ocorre por integração com VM Windows Server, nunca por imagem que alegue substituir AD DS sem validação.

O servidor de e-mail de teste deve compartilhar apenas a rede privada necessária com GLPI e o cliente sintético, sem acesso direto pela IA. Validar o [roteiro de e-mail](email-testes.md), incluindo TLS, coletor e retorno ao ticket original.

Não há comando de implantação a executar nesta etapa. Veja a [topologia do laboratório](laboratorio.md).
