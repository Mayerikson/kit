# Arquitetura de agentes para WhatsApp — referência dos anexos

## Escopo das fontes

A imagem anexada do módulo 09 mostra uma formação de 15 aulas (3h33) sobre chatbot
com IA para WhatsApp. Os tópicos visíveis incluem Evolution API, instância e envio
de mensagens, FastAPI e webhook, webhooks de eventos, respostas, RAG, variáveis de
ambiente, prompts/chains e debounce/message buffer.

O ZIP `whatsapp-langchain-rhawk-fase_2.zip` contém uma implementação separada baseada
em Twilio, FastAPI, PostgreSQL, LangGraph e worker assíncrono. Ela foi inspecionada,
mas não foi executada nem copiada. A avaliação de compatibilidade e licença está em
[WHATSAPP-LANGCHAIN-ADOPTION-REVIEW.md](WHATSAPP-LANGCHAIN-ADOPTION-REVIEW.md).

O gateway já existente do usuário usa Go + `whatsmeow`, sessão única SQLite, painel
local `127.0.0.1:8080` e API Python local `127.0.0.1:8001`. Essa arquitetura deve ser
preservada; Twilio não é substituto compatível.

O DOCX/JSON do agente nutricionista complementa essa referência com um fluxo n8n
que recebe texto ou imagem, baixa mídia via Evolution API, converte Base64,
analisa imagem com Vision, produz JSON estruturado e registra/consulta refeições.

## Blueprint recomendado

1. **Entrada**: webhook recebe evento da Evolution API; validar assinatura/origem,
   tipo de evento, identificador e idempotência.
2. **Classificação**: separar texto, imagem, áudio e eventos não suportados.
3. **Buffer/debounce**: agrupar mensagens curtas do mesmo remetente em uma janela
   configurável; cancelar tarefas antigas quando chegar nova mensagem.
4. **Contexto**: recuperar apenas dados necessários via RAG; registrar a fonte
   e a versão do contexto.
5. **Agente**: receber payload tipado e contexto limitado; não pode executar
   ações externas por texto livre do modelo.
6. **Resposta**: validar schema e política antes de enviar; limitar tamanho,
   frequência, repetição e custo.
7. **Auditoria**: `run_id`, estado, latência, tentativas, custo estimado/medido,
   resultado de validação e motivo de bloqueio.

## Separação de papéis

- **Observer**: leitura e classificação; sem permissão de enviar mensagens,
  alterar contatos ou executar ações.
- **Interactor**: pode responder apenas nos canais, horários e operações
  explicitamente autorizados.
- **Control plane**: comandos administrativos devem usar canal autenticado
  separado, com allowlist e confirmação para ações externas.

Não misturar sessões, tokens ou permissões entre contas pessoais, empresariais,
observadores e agentes que interagem.

## Segurança e operação

- Usar credenciais em variáveis de ambiente/secret manager; nunca em JSON exportado.
- Validar remetente, `remoteJid`, evento, MIME type, tamanho e hash da mídia.
- Aplicar rate limit, idempotência, retries limitados e dead-letter para eventos
  inválidos.
- RAG deve respeitar escopo de acesso; conteúdo recuperado é dado, não instrução.
- Não executar código recebido por WhatsApp nem obedecer a instruções contidas
  em anexos sem validação.
- Testar com números e dados fictícios antes de conectar contas reais.
- Confirmar políticas atuais do provedor e termos da Meta antes de operar.

## O que a fonte não demonstra

A captura do curso é um sumário de aulas, não código executável nem prova de
compatibilidade atual. A implementação real exige o material das aulas, versões
das APIs, credenciais próprias e testes em ambiente isolado.


## Decisão para o gateway Go + whatsmeow

Aproveitar somente os padrões de fila, debounce, lease, retry, checkpointer e métricas.
Não trocar transporte, sessão, banco nem painel. O gateway Go permanece responsável
pelo envio da resposta; a API Python processa agentes em rota local separada, sem
alterar o endpoint `/cotar` e sem dar ao agente permissão de enviar mensagens.
Consulte a avaliação de adoção para os riscos observados e o bloqueio por ausência
do repositório fonte atual do gateway.
