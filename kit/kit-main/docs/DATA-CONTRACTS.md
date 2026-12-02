# Contratos de dados

Contrato de dados é um acordo versionado entre produtor e consumidor. Deve
documentar campos e tipos, campos obrigatórios, regras de qualidade, versão,
compatibilidade e responsabilidades.

## Modelo mínimo

```json
{
  "schema_version": "produto.event.v1",
  "event_id": "evt-unique",
  "run_id": "run-unique",
  "timestamp": "2026-12-02T10:00:00Z",
  "producer": "componente-produtor",
  "consumer": "componente-consumidor",
  "status": "PASS",
  "evidence_refs": ["reports/check-001.json"]
}
```

## Regras

1. Validar antes de persistir ou encaminhar.
2. Rejeitar payload incompatível; não renomear campo silenciosamente.
3. Manter produtor, consumidor e responsável explícitos.
4. Mudança incompatível exige nova versão, migração documentada e testes.
5. Campos opcionais ausentes continuam desconhecidos; não inventar valores.
6. Registrar contagem de aceitos/rejeitados e motivo, sem duplicar payload privado.
7. Preservar contratos anteriores durante migração e definir prazo de descontinuação.

## Aplicação nos projetos

- Biblr: `biblr.event.v1`, `biblr.asset-provenance.v1`, checklist de compliance e `biblr.voice-profile.v1`.
- Fitness Manager: `fitness.workout-entry.v1` e `fitness.execution-event.v1`.

Consulte os contratos específicos nos repositórios consumidores.


## Exemplo de mudança incompatível

Se `categoria_id` passar a chamar-se `tag_id`, não aceite os dois campos sem
regra e não faça rename silencioso. Publique `produto.event.v2`, documente a
migração, defina por quanto tempo o consumidor aceita v1/v2 e teste eventos
válidos e inválidos antes de liberar o produtor novo.

Fluxo de validação: evento recebido → validar contrato → se válido, encaminhar;
se inválido, rejeitar/quarentenar e registrar o motivo, sem alimentar o pipeline.
