# Método de trabalho

## Planejar, implementar e verificar

Especifique o resultado observável, o escopo e os limites antes de escrever código. Em uma tarefa curta, registre esses três itens em poucas linhas. Quando a mudança afetar interfaces, persistência, permissões ou decisões difíceis de reverter, documente alternativas, critérios de aceite e recuperação em [DECISOES.md](DECISOES.md). Registre a justificativa técnica resumida e a evidência da decisão.

Uma revisão com contexto independente, inspirada no Elephant Goldfish, pode ajudar em mudanças maiores. Entregue ao revisor a especificação, o diff ou o trecho pertinente e os critérios de aceite. Peça que aponte lacunas e suposições. Registre quando a mesma sessão implementou e revisou.

## Escolher a menor mudança completa

Aplique esta ordem até encontrar uma opção que satisfaça os critérios de aceite:

1. Reutilize um serviço, componente, validação ou padrão que o projeto já usa.
2. Avalie um recurso nativo da plataforma ou da biblioteca padrão.
3. Use uma dependência já instalada e compatível com a tarefa.
4. Escreva código novo para o que ainda faltar. Justifique uma nova dependência quando as opções anteriores forem insuficientes.

Confira o fluxo de ponta a ponta, inclusive os pontos de entrada, os dados já gravados e os testes aplicáveis. Preserve os controles de segurança, acessibilidade, tratamento de erros e integridade dos dados. Use o resultado e a manutenção como critérios de escolha. Na entrega, registre o que foi reaproveitado, a evidência do aceite e a próxima ação.

Referência de método: [Ponytail](https://github.com/dietrichgebert/ponytail).

## Bounded efficiency

- Defina o escopo e, quando houver etapas caras ou demoradas, um limite de tempo, chamadas ou custo apropriado à tarefa. Em projeto de orçamento zero, trabalhe com ferramentas locais, sem criar despesas recorrentes.
- Comece pelo fluxo normal e pelo teste que mais rapidamente distingue sucesso da falha suspeita. Use testes amplos quando a mudança ou o risco os justificar.
- Após uma falha, compare comando, entradas, código e tipo de erro. Se nada relevante mudou, registre o bloqueio. Com hipótese nova ou correção aplicada, repita o teste focado.
- Aproveite o cache, a persistência de estado e a retomada quando o projeto já os usa. Em operações com efeito externo, verifique que uma reexecução não duplica o efeito.

## Gate e aprendizado com erros

- Defina um comando único de verificação (por exemplo, lint e testes) e execute-o antes de dar a tarefa como pronta. Se o projeto usa CI, rode o mesmo comando no pull request.
- Se o gate falhar, corrija a causa. Altere um teste somente quando ele estiver errado e registre o motivo.
- Transforme um erro que possa voltar em um sinal permanente: teste, regra no `AGENTS.md`, hook ou permissão negada.

## Explain observability

Toda conclusão deve permitir que outra pessoa encontre a evidência. Em pipelines que já usam `run_id`, inclua esse identificador. Em revisão estática, use o commit e `arquivo:linha`. Em testes, guarde o comando, a saída resumida e o ambiente.

| Status | Significado |
| --- | --- |
| PASS | A condição foi exercitada e o resultado esperado foi observado. |
| FAIL | A condição foi exercitada e o resultado divergiu do esperado. |
| BLOCKED | Um impedimento identificado travou a verificação. |
| NOT_RUN | A verificação planejada ficou sem execução. |
| NOT_APPLICABLE | O controle ou teste fica fora do escopo. |

Modelo de saída:

```text
Escopo e referência:
Etapa e status:
Comando executado, arquivo ou relatório:
Esperado e observado:
Próxima ação:
Revisão independente:
```

Evite transcrever logs inteiros. Registre eventos, identificadores, resultado e motivo com dados minimizados. Um teste cobre o cenário exercitado. Uma conclusão de leitura de código deve ser apresentada como tal.

Em rotinas automáticas, registre o identificador da execução, o modo ou ambiente, a contagem de itens aceitos e rejeitados e o status final. Guarde a evidência citada em um local que sobreviva à execução. Defina quem é avisado quando a rotina falhar ou não rodar.

## Ferramentas opcionais

As seções sobre limites das ações, revisor, gate e rotinas automáticas se inspiram no [ProjetoDoZero2026](https://github.com/lvgalvao/ProjetoDoZero2026).

Elephant Goldfish ajuda na revisão de especificações com contexto independente. Harness² inspira comparar uma execução de referência com uma mudança por vez. Anatel ai-skills pode servir como referência para instruções e evidências de revisão. Os materiais do Sandeco e do Antares podem inspirar fluxos editoriais e prompts específicos. MausBot pode ajudar a consultar relatórios se houver trabalho recorrente e ganho medido. O kit funciona sem instalar essas ferramentas.
