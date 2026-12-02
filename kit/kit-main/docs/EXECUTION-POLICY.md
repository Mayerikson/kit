# Política reutilizável de execução limitada

O Kit define o contrato, mas cada aplicação escolhe valores compatíveis com sua carga, hardware e risco. Os valores em `templates/execution-policy.example.json` são apenas um perfil de desenvolvimento local; não devem ser copiados como limites universais.

## Controles mínimos

- Tempo máximo total e, quando necessário, timeout por operação.
- Limites de chamadas, tokens, custo, tentativas, agentes paralelos e tamanho de entrada/saída.
- Condições explícitas de parada e estado retomável após bloqueio.
- Aprovação humana preservada para ações externas, publicação, envio e gravação sensível.
- Registro de `run_id`, status, reason code, duração e custos diferenciados entre estimados e confirmados.
- Não armazenar cadeia de pensamento privada, credenciais, payloads sensíveis ou dados pessoais desnecessários.

## Uso

1. Copie `templates/execution-policy.example.json` para um arquivo local do projeto.
2. Ajuste limites com base em medições, não em palpites.
3. Valide com `python tools/validate_execution_policy.py caminho/da-policy.json`.
4. Mapeie cada limite para o mecanismo real da aplicação. Um arquivo válido não aplica limites automaticamente.
5. Teste que cada limite interrompe a operação com `BLOCKED`, preserva o estado e registra a evidência.

## Integração atual

| Projeto | Controles existentes | Decisão |
|---|---|---|
| Biblr | Orçamento de chamadas/tokens/custo/tentativas/cenas/tempo, cache por hash, circuit breaker e observabilidade por execução | Preservar; a camada de renderização passa a emitir metadados de engine e probe |
| Fitness Manager | Timeout e tokens do LLM local, limites de áudio/perguntas/polling, retry limitado e traces SQLite com allowlist de campos | Preservar os limites existentes; não adicionar Redis, LangGraph ou telemetria remota |
| WhatsApp | Blueprint de workers/fila/retries | Aplicar somente quando o runtime real Evolution API estiver disponível; não ativar integrações sem credenciais e testes |

## Status de execução

`PASS`, `FAIL`, `BLOCKED`, `SKIPPED`, `NOT_RUN` e `NOT_APPLICABLE` devem manter os significados do [contrato de trace](TRACE-CONTRACT.md). Não declarar uma operação PASS apenas porque o processo terminou sem exceção: verificar o resultado.
