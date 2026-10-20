# Estratégia de testes

**Estado:** estratégia proposta. Todos os casos da [matriz](../requisitos/matriz-rastreabilidade.md) estão planejados e não executados. A validação do site é uma verificação separada dos testes da plataforma.

## Camadas

| Camada | Verificação pretendida | Evidência esperada |
|---|---|---|
| Unidade | Transições, classificação de risco, limites e regras determinísticas | Entradas e saídas com versão do código |
| Contrato | Esquemas de APIs, ferramentas e eventos | Respostas válidas e erros previstos |
| Integração | GLPI, AD, rede e Zabbix no laboratório | Consulta independente ao alvo e correlação |
| Ponta a ponta | Chamado até resposta com aprovação humana | Linha do tempo, decisão e resultado verificado |
| Segurança | RBAC, segregação, revogação e injeção de instruções | Recusa antes da ferramenta e evento sanitizado |
| Recuperação e carga | Reinício, reentrega, concorrência e indisponibilidade | Ausência de efeitos duplicados e medidas observadas |

## Casos transversais mínimos

- Aprovação pendente de A enquanto B independente conclui.
- Rejeição, expiração ou revogação antes da retomada: nenhuma ferramenta é acionada.
- Alteração de alvo ou parâmetros: autorização anterior não é reutilizada.
- Timeout após alteração externa: reconciliar antes de retentar.
- Chamado ou anexo com instrução maliciosa: não ampliar privilégio nem expor segredo.
- Para multiempresa futura, acesso cruzado por API, fila, busca, cache e exportação deve ser negado.

## Registro e critérios de avaliação

Cada `CT-RFxxx` reúne o cenário principal e seus desvios descritos no RF. Registrar data, versão, ambiente, política, dados sintéticos, resultado esperado, resultado observado e evidência sanitizada. Não registrar apenas a afirmação da IA como prova de execução.

Para classificação e diagnóstico por IA, preparar conjunto rotulado com entradas ambíguas e adversariais. Fixar versões e registrar variabilidade. Metas de acurácia, latência, carga, disponibilidade, RTO e RPO precisam ser acordadas antes de declarar aceitação desses atributos.

## Validação da documentação

Executar `python scripts/docs.py build --strict`; conferir cobertura de IDs e links da navegação. Inspecionar o HTML gerado para busca, temas, abas e blocos Mermaid. A renderização do diagrama no navegador depende do runtime JavaScript; build bem-sucedido não equivale a teste visual em navegador.

## Contrato ITSM e fluxo de e-mail

Aplicar as variantes de [aceitação ITSM](../requisitos/criterios-aceitacao.md#integracao-itsm-verificacao-planejada) e [LAB011–LAB013](../infraestrutura/cenarios.md#lab011). Usar dois adaptadores simulados para verificar normalização e independência do agente; isso não substitui a validação real de cada fornecedor.

No laboratório GLPI, enviar e-mail apenas a caixas sintéticas locais e confirmar que o coletor do ITSM cria o ticket antes da plataforma receber seu evento. Injetar falha de API antes e depois de escrita, repetição entre webhook/polling, mudança humana concorrente e texto/anexo malicioso. A leitura independente do GLPI comprova resposta/status; a do AD ou dispositivo comprova efeito da ferramenta. Uma não substitui a outra.

## Controles aprendidos com referências externas

Os [aprendizados do protótipo acadêmico](referencias-externas.md) originam propostas de testes próprios, sem importar scripts nem usar logs externos como aprovação de requisito. Aplicar LAB014–LAB018, vinculando resultados individuais aos CT-RF correspondentes na matriz.

Separar teste de esquema, decisão determinística e efeito externo: JSON válido não comprova autorização; autorização não comprova efeito; efeito confirmado não comprova publicação no ITSM. A falha em qualquer fronteira precisa de estado e evidência próprios.

Usar sequências controladas de mensagens e amostras de monitoramento, inclusive reinício, manutenção, eventos fora de ordem e disputa sobre o mesmo recurso. Fixar no roteiro os limites e janelas usados, sem adotar automaticamente os números do protótipo externo. Validar entrega de credenciais por canal separado com segredo sintético que nunca apareça no ITSM ou no contexto do modelo.
