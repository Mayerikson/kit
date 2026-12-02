# Handoff do projeto

**Projeto:** [nome]  
**Objetivo:** [quem usa e qual problema resolve]  
**Versão ou commit:** [referência verificada]  
**Atualizado em:** [data]

## Estado atual

| Fluxo | Estado de implementação | Verificação e evidência |
| --- | --- | --- |
| [fluxo principal] | [implementado / parcial / planejado] | [comando, resultado e referência] |

## Como reproduzir

- **Ambiente:** [SO, runtime e dependências necessárias].
- **Comando de entrada:** [comando usado no projeto].
- **Dados de teste e isolamento:** [como criar ou usar fixtures fictícias].
- **Resultados esperados:** [artefatos, resposta ou estado observável].

## Última entrega

- **Mudança e motivo:** [descrição objetiva].
- **Verificação:** [comandos realmente executados e resultado].
- **Revisão independente:** [sim / não / pendente].
- **Pendências e bloqueios:** [item, status e motivo].
- **Próxima ação:** [uma ação concreta e seu critério de conclusão].

## Manutenção do kit

### 30/11/2026 · Estrutura, reaproveitamento e revisão

- **Mudança:** documentos movidos para `docs/` e `agents/`; incorporada a ordem de reaproveitamento; adicionados limites das ações, revisor, gate, aprendizado com erros e registro de rotinas automáticas.
- **Verificação:** links locais da raiz, de `docs/` e de `agents/` conferidos; `git diff --check` sem erros.
- **Revisão independente:** não.
- **Próxima ação:** aplicar o kit em uma tarefa de um projeto real e registrar o resultado.

### 02/12/2026 · Trilha de decisão verificável

- **Mudança:** formalizado o contrato de decisão auditável sem armazenamento de cadeia de pensamento privada; definidos campos mínimos de evento, status, orçamento, verificação e privacidade.
- **Verificação:** revisão estática dos documentos e dos links relativos; teste automatizado não aplicável (repositório documental).
- **Revisão independente:** pendente.
- **Próxima ação:** aplicar o contrato aos projetos Biblr e Fitness-Manager e comparar os eventos reais com os campos mínimos.

### 02/12/2026 · Regras de conteúdo sintético e evidências

- **Mudança:** incluídos exemplos práticos de divulgação de IA no YouTube e rotulagem da Meta, com fontes oficiais e distinção entre assistência de produção e mídia sintética realista.
- **Verificação:** revisão documental e conferência das fontes oficiais; testes automatizados não aplicáveis ao repositório documental.
- **Revisão independente:** não.
- **Próxima ação:** revalidar as fontes na data de cada publicação e registrar a decisão no checklist do projeto consumidor.


## Atualização — anexos recebidos
- Ver `docs/ANEXOS-INTEGRADOS.md` para mapa, decisões e pendências.
- Oito agentes e oito skills de processos estão instalados em `.claude/agents/` e `.claude/skills/`.
- Blueprint WhatsApp, catálogo Arsenal e referência ROAS foram adicionados em `docs/`.


### 02/12/2026 · Política reutilizável de execução limitada

- **Mudança:** adicionados template JSON, JSON Schema, validador Python padrão e skill `execution-audit`; documentado o mapeamento para Biblr e Fitness Manager.
- **Verificação:** `python tools/validate_execution_policy.py templates/execution-policy.example.json` — PASS; validação negativa executada em fixture temporária — PASS.
- **Revisão independente:** pendente.
- **Próxima ação:** aplicar a política por projeto com limites derivados de medições e testes de parada.


### 02/12/2026 · Avaliação do WhatsApp LangChain

- **Mudança:** inspeção do ZIP Fase 2 e atualização da arquitetura de integração com o gateway Go + whatsmeow existente. Documentados riscos de assinatura Twilio incompleta, rotas administrativas sem autenticação, PII em logs, rate limit em memória e ausência de envio outbound no worker.
- **Decisão:** não copiar nem distribuir código do anexo; a licença restringe o uso a membros TOPHAWKS verificados e exige repositório privado. Reaproveitar somente padrões arquiteturais compatíveis, sem substituir a sessão whatsmeow, o painel ou o endpoint `/cotar`.
- **Estado:** integração de código BLOCKED porque o repositório fonte atual Go/Python não foi anexado; o PRD está disponível, mas não basta para alterar e testar o gateway.
- **Verificação:** revisão estática dos arquivos do ZIP e checagem de links locais do Kit — PASS. Nenhum serviço ou webhook executado.
- **Revisão independente:** pendente.
