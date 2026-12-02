# Arsenal da Comunidade — catálogo de padrões avaliados

Fonte: `arsenal_da_comunidade-main.zip`, projeto colaborativo TOP HAWKS.

## Componentes identificados

| Pasta | Padrão | Decisão de uso |
|---|---|---|
| `collaborative_workflows/` | Planner → especialistas (pesquisa/escrita) → síntese | Referência para tarefas multi-etapas; exigir limites de custo, validação e fontes |
| `history_summarization/` | Sumarização de histórico com LangGraph/LangMem | Experimento; testar perda de contexto e limites antes de produção |
| `creator/` | Pesquisa, curadoria, roadmap e revisão de qualidade | Referência para pesquisa e geração de planos de estudo |
| `code_agent/` | Agentes paralelos + juiz LLM + executor Python | Não importar para produção sem sandbox; o README do próprio projeto alerta que o executor acessa o sistema de arquivos local |

## Regras de adoção

1. Não copiar o repositório inteiro para os projetos consumidores.
2. Registrar licença, versão, dependências e origem antes de copiar código.
3. Fazer threat model para ferramentas, execução de código, scraping e credenciais.
4. Comparar custo, latência, qualidade e taxa de erro contra baseline simples.
5. Preferir workflow determinístico quando não houver benefício comprovado de agentes.
6. Exigir fixtures, testes de regressão, limites de chamadas e logs sem dados sensíveis.

## Próximos candidatos

- Kit: catálogo e padrões de colaboração, sumarização e revisão.
- Biblr: adaptar apenas pesquisa/curadoria e síntese editorial; nunca permitir que
  agentes publiquem sem gate humano.
- Fitness Manager: não adicionar agentes paralelos ao caminho de registro local;
  manter validação determinística e confirmação humana.
