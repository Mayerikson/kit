# Harness Engineering — anexos incorporados

Este índice conecta o material `Material.txt` (Harness Engineering e construção
de projeto completo) aos padrões existentes no Kit.

## Regras operacionais

- O agente deve ler `AGENTS.md`, handoff e instruções locais antes de editar.
- Cada tarefa declara objetivo, escopo, critério de aceite, riscos e orçamento.
- Separar planejamento, execução, verificação e ação externa.
- Registrar decisões, estado, evidências e resultado observado.
- Não persistir chain-of-thought privado; registrar resumo de decisão, alternativas,
  justificativa verificável e referências de evidência.
- Limitar chamadas, tokens, tentativas, tempo, arquivos alterados e custo.
- Ações externas (push, publicação, envio de mensagens, escrita em serviços)
  exigem autorização explícita e confirmação do resultado.

## Agentes e skills de processos

O pacote anexado adiciona oito comandos Claude Code:
`/priorizar`, `/mapear`, `/padronizar`, `/medir`, `/desvio`, `/projeto`,
`/ideias` e `/treinar`.

Os agentes estão em `.claude/agents/` e as skills em `.claude/skills/`.
Após copiar o Kit para outro projeto, revise os caminhos e reinicie o Claude Code
se os comandos não aparecerem. A IA propõe; o executor valida e o dono aprova.
