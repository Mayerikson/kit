# Projetos de referência

Os casos abaixo mostram como aplicar o kit. O estado operacional de cada projeto pertence ao seu próprio repositório, aos resultados de CI e ao handoff atualizado.

| Projeto | Padrão reutilizável | Evidência que fecha o próximo marco |
| --- | --- | --- |
| [Biblr](https://github.com/Mayerikson/Biblr) | Pipeline por etapas, aprovação humana, contrato de eventos, Voice Lab, checklist de compliance vinculado a hash, cache e orçamento. | Render real com TTS/ativos licenciados, auditoria auditiva e checklist aprovado; demo técnica usa mídia de teste. |
| [Fitness-Manager](https://github.com/Mayerikson/Fitness-Manager) | Local-first, contratos versionados, auditoria, deduplicação, restauração e sugestões de treino baseadas em histórico com revisão humana. | Validar recomendações com dados fictícios, progressão condicionada a RIR e regressão do banco/backup no CI. |
| [Digisystem Jobs Engine](https://github.com/Mayerikson/digisystem-jobs-engine) | Coleta, planejamento, geração, validação e publicação com estado persistido e resumo de execução. | Distinguir execução normal sem post, bloqueio por validação e publicação confirmada. Em nova execução, verificar ausência de duplicidade. |
| CR Limpezas | Integração WhatsApp/CRM, agenda e pagamentos com transições validadas no backend, homologação em staging, regressão e preservação de dados. | Conferir, em teste, reserva, pagamento confirmado e atualização do CRM. Testar repetição de evento e recuperação sem usar dados de clientes no repositório público. |

Escolha os controles pela natureza do projeto. Aprovação editorial cabe ao Biblr. Confirmação de registros e restauração de backups são centrais no Fitness-Manager. Regras de reenvio e confirmação externa merecem atenção no Jobs Engine e nas integrações de pagamentos.
