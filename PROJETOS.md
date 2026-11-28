# Projetos de referência

Os casos abaixo mostram como aplicar o kit. O estado operacional de cada projeto pertence ao seu próprio repositório, aos resultados de CI e ao handoff atualizado.

| Projeto | Padrão reutilizável | Evidência que fecha o próximo marco |
| --- | --- | --- |
| [Biblr](https://github.com/Mayerikson/Biblr) | Pipeline por etapas, aprovação humana vinculada à versão do roteiro e storyboard, mídia externa, cache por conteúdo, créditos e DRY_RUN. | Render do piloto de Rute 1 com voz e imagens revisadas, créditos quando aplicáveis e MP4 conferido. A demo técnica usa mídia de teste. |
| [Fitness-Manager](https://github.com/Mayerikson/Fitness-Manager) | Local-first com Python/SQLite, confirmação anterior à gravação, auditoria, deduplicação e restauração isolada. | Com dados fictícios, verificar confirmação pelo Telegram, duplicidade e recuperação de backup. Validar o ambiente Windows e o CI para fechar o beta. |
| [Digisystem Jobs Engine](https://github.com/Mayerikson/digisystem-jobs-engine) | Coleta, planejamento, geração, validação e publicação com estado persistido e resumo de execução. | Distinguir execução normal sem post, bloqueio por validação e publicação confirmada. Em nova execução, verificar ausência de duplicidade. |
| CR Limpezas | Integração WhatsApp/CRM, agenda e pagamentos com transições validadas no backend, homologação em staging, regressão e preservação de dados. | Conferir, em teste, reserva, pagamento confirmado e atualização do CRM. Testar repetição de evento e recuperação sem usar dados de clientes no repositório público. |

Escolha os controles pela natureza do projeto. Aprovação editorial cabe ao Biblr. Confirmação de registros e restauração de backups são centrais no Fitness-Manager. Regras de reenvio e confirmação externa merecem atenção no Jobs Engine e nas integrações de pagamentos.
