# Contrato de trilha de decisão e execução

## Objetivo

Padronizar o mínimo necessário para verificar tarefas assistidas por IA nos projetos que adotam o kit. Este contrato não exige um framework de agentes, banco específico ou serviço externo.

## 1. Decisão auditável

Uma decisão deve registrar:
- objetivo e escopo;
- restrições, permissões e orçamento;
- alternativas relevantes consideradas;
- opção selecionada e códigos de critério;
- referências de evidência;
- incertezas e itens não verificados;
- verificação executada e resultado.

**Não registrar cadeia de pensamento privada.** Registrar justificativas curtas, critérios, fatos observáveis e referências verificáveis.

## 2. Evento de execução

Esquema mínimo recomendado:

```json
{
  "event_id": "evt-unique",
  "run_id": "run-unique",
  "timestamp": "2026-12-02T10:00:00Z",
  "component": "pipeline",
  "action": "verify_artifact",
  "status": "PASS",
  "reason_code": "artifact_matches_expected",
  "duration_ms": 124,
  "evidence_refs": ["reports/check-001.json"]
}
```

Os nomes e os valores devem ser adaptados ao domínio. Não inclua mensagens brutas, tokens, segredos, dados pessoais ou payloads de saúde em eventos de observabilidade.

## 3. Status canônicos

- `PASS`: condição executada e confirmada.
- `FAIL`: condição executada e divergente.
- `BLOCKED`: execução interrompida por limite, permissão, gate ou dependência.
- `SKIPPED`: etapa dispensada por idempotência ou regra explícita.
- `NOT_RUN`: verificação planejada que não foi executada.
- `NOT_APPLICABLE`: controle fora do escopo.

`PASS` não deve ser atribuído apenas porque uma ferramenta respondeu sem erro. A condição de aceite precisa ter sido verificada.

## 4. Bounded efficiency

Cada execução deve definir os limites aplicáveis:
- tempo total e timeout por operação;
- chamadas e tokens estimados;
- custo estimado e custo confirmado, quando disponível;
- número de tentativas;
- tamanho e quantidade de entradas;
- concorrência e uso de memória/disco, quando relevantes.

Antes de uma operação cara, reserve o orçamento conhecido. Depois, registre o consumo real ou marque-o como estimado. Ao atingir um limite, interrompa com `BLOCKED`, preserve o estado retomável e informe a próxima ação. Não remova aprovação humana para reduzir latência.

## 5. Verificação independente

Separar:
1. geração ou execução;
2. verificação do resultado;
3. ação externa.

Para artefatos, conferir existência, formato, integridade e conteúdo mínimo. Para gravações, conferir a transação e o identificador persistido. Para publicação ou envio, exigir autorização explícita e confirmação do provedor.

## 6. Retenção e privacidade

- Usar IDs de correlação, códigos de motivo e metadados minimizados.
- Redigir segredos antes de persistir eventos.
- Não duplicar payloads sensíveis em logs.
- Definir retenção proporcional ao risco.
- Em projetos locais, preferir armazenamento local já existente a uma nova stack de telemetria.

## 7. Gate de entrega

Uma entrega só pode ser descrita como concluída quando:
- os testes relevantes foram executados;
- os resultados e comandos foram registrados;
- falhas e limitações estão explícitas;
- o diff foi revisado;
- a verificação independente foi identificada como realizada ou pendente.
