# Avaliação do anexo WhatsApp LangChain — integração sem substituir o gateway existente

Data da inspeção: 02/12/2026

## Fontes e escopo

Foi inspecionado o ZIP `whatsapp-langchain-rhawk-fase_2.zip`, incluindo README, arquitetura, configuração, webhook, fila PostgreSQL, worker, processador, rotas administrativas e licença. A avaliação é de compatibilidade arquitetural; não foi executado nem implantado serviço, banco, webhook ou sessão WhatsApp.

Também foi considerado o PRD do projeto existente `Whatsmeow Python Gateway` (21/11/2026), que define Go + `whatsmeow`, sessão única persistida em `data/whatsapp.db`, painel local `127.0.0.1:8080`, API Python em `127.0.0.1:8001`, autenticação local `X-API-Key` e comandos `/cotar`, `/ajuda` e `/id`.

## Diferença entre os projetos

| Dimensão | Gateway existente | Anexo WhatsApp LangChain |
|---|---|---|
| Transporte WhatsApp | Go + whatsmeow | Twilio webhook |
| Sessão | Uma sessão persistida em SQLite | Conta/endpoint Twilio |
| API | Python local, contrato `/cotar` | FastAPI, `/webhook/twilio` |
| Fila | Implementação do gateway existente | PostgreSQL `message_queue`, debounce, lease e retry |
| Agentes | Integração existente a preservar | Loader dinâmico + LangGraph |
| Memória | Não substituir o estado atual | Checkpointer e store semântico PostgreSQL |
| Resposta WhatsApp | Enviada pelo gateway Go | O worker salva a resposta no banco; envio Twilio está pendente no README |
| Operação | Painel local e controle do bot | API + worker + PostgreSQL; painel completo pendente |

**Conclusão:** não é um drop-in replacement. Trocar o gateway pelo anexo mudaria o transporte, a sessão e a persistência, contrariando a arquitetura já adotada. Não iniciar uma segunda sessão nem migrar para Twilio.

## Padrões aproveitáveis (conceito, não cópia de código)

- Separar recepção HTTP de execução lenta do agente.
- Fila com estados, idempotência, lease e retry limitado.
- Debounce configurável por remetente e agente.
- Checkpointer para contexto da conversa e memória semântica separada.
- Loader de agentes com catálogo e contratos tipados.
- Métricas de fila, falhas e latência.

Esses padrões podem ser implementados no runtime Go/whatsmeow + Python existente, mantendo a mesma sessão e o painel. A fila deve ser dimensionada ao uso real; não introduzir PostgreSQL só para replicar o exemplo.

## Riscos observados no anexo

1. `.env.example` define `VALIDATE_TWILIO_SIGNATURE=false`. Além disso, `validate_twilio_signature()` declara que a validação criptográfica completa ainda não foi implementada; quando habilitada, verifica somente a presença do header.
2. As rotas administrativas `/api/agents`, `/api/chats`, `/api/chats/{phone_number}` e `/api/metrics` não apresentam dependência de autenticação no código inspecionado.
3. O webhook e o worker registram o telefone em logs estruturados; o processador também registra a mensagem de erro bruta. Isso não atende ao padrão de minimização de dados do Kit.
4. O rate limit é mantido em memória por processo; não coordena múltiplas instâncias e reinicia com o processo.
5. O `.env.example` usa `postgres:postgres` como credencial demonstrativa; não deve ser reutilizada em produção.
6. O README informa que o worker ainda não envia a resposta via API Twilio. Logo, a presença da fila e do agente não demonstra um ciclo completo de atendimento.

## Licença do anexo

O arquivo `LICENSE` restringe uso a membros atuais e verificados da comunidade TOPHAWKS, exige atribuição e proíbe repositório público/irrestrito. Não copiar arquivos, código, prompts ou assets para os projetos do usuário nem distribuir esse ZIP em pacotes agregados, salvo se o titular tiver os direitos de uso previstos e cumprir as condições. Esta avaliação registra apenas conclusões arquiteturais independentes.

## Plano seguro para o gateway existente

1. Preservar Go + whatsmeow, sessão única, SQLite, painel local e a API `/cotar` existente.
2. Manter o scraper de medicamentos como função de negócio compartilhada com o bot Telegram; não duplicar nem substituir por resposta generativa.
3. Se os quatro agentes forem ligados ao WhatsApp, expor uma rota local separada para mensagens de agente, sem alterar o contrato `/cotar`; usar `request_id` idempotente, `agent_id` allowlisted, remetente autorizado e payload tipado.
4. Deixar o Go responsável por enviar a resposta ao chat original. O agente não recebe credenciais nem capacidade de enviar mensagens diretamente.
5. Aplicar limites de tamanho, tempo, tokens, custo, tentativas, concorrência e tamanho da fila antes de habilitar execução de agentes.
6. Registrar `run_id`, status, reason code, latência, consumo e resultado de validação; mascarar remetentes e excluir mensagens, transcrições e payloads privados dos logs.
7. Manter Telegram como canal de controle administrativo separado, com allowlist e confirmação para ações externas.
8. Testar em modo simulado com números fictícios antes de conectar a conta real.

## Estado

- **Integração de código com o gateway Go:** BLOCKED — o repositório fonte do gateway Go/Python não está entre os anexos desta entrega; há o PRD, mas não o código atual para editar e testar.
- **Twilio/PostgreSQL do anexo:** NOT_ADOPTED — incompatível com a sessão whatsmeow e não necessário para o primeiro passo.
- **Licença do anexo:** RESTRICTION_REVIEW_REQUIRED — verificar elegibilidade de uso antes de qualquer execução ou modificação do ZIP.
