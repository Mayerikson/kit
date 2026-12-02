# Kit de engenharia para projetos com IA

Estrutura para iniciar, manter e retomar projetos de software em qualquer repositório. Funciona com Markdown, Git e as ferramentas de teste do próprio projeto. APIs de IA e plugins são opcionais.

## Começar

1. Em um projeto novo, copie `AGENTS.md`, `HANDOFF.md`, `docs/`, `agents/` e `.claude/` para a raiz. Escreva o README do produto com objetivo, instalação, comando principal e link para o handoff.
2. Em um repositório existente, incorpore apenas os trechos úteis às instruções, ao handoff e às decisões que já existem. Mantenha o README do produto e os caminhos adotados nele.
3. Preencha o [handoff](HANDOFF.md) com versão ou commit, estado por fluxo, verificações, pendências e próxima ação.
4. Dê à IA uma tarefa concreta. Exemplo: “Leia o AGENTS.md e o handoff. Revise a confirmação do Telegram usando dados fictícios. Informe o resultado e a evidência de cada teste.”
5. Revise o diff e os resultados antes do merge. Atualize o handoff na mesma entrega quando o estado do projeto mudar.

## Arquivos

| Arquivo | Para que usar |
| --- | --- |
| [AGENTS.md](AGENTS.md) | Instruções para IAs e pessoas que vão alterar o projeto. |
| [HANDOFF.md](HANDOFF.md) | Modelo do estado atual e do ponto de retomada. |
| [Método de trabalho](docs/METODO.md) | Especificação proporcional, bounded efficiency e explain observability. |
| [Decisões](docs/DECISOES.md) | Modelo de ADR e comparação com uma execução de referência. |
| [Projetos de referência](docs/PROJETOS.md) | Aplicações no Biblr, Fitness-Manager, Digisystem Jobs Engine e CR Limpezas. |
| [Revisor](agents/revisor.md) | Revisão do diff com veredito e evidência, sem editar. |
| [Revisor de segurança](agents/security-agent.md) | Instruções portáteis para revisão defensiva com dados fictícios. |

O [revisor de segurança](agents/security-agent.md) pode ser chamado explicitamente em uma sessão com acesso ao repositório. Em ferramentas com delegação, passe a ele o escopo e as evidências necessárias.

Para subir o kit como repositório próprio, extraia o ZIP e abra o CMD dentro da pasta que contém este README. Crie um repositório vazio no GitHub e execute um comando por vez. Substitua `SEU-USUARIO` e `SEU-REPOSITORIO` pelo endereço real.

```cmd
git init -b main
git add -- README.md AGENTS.md HANDOFF.md docs agents .claude
git commit -m "Adiciona kit de engenharia para projetos com IA"
git remote add origin https://github.com/SEU-USUARIO/SEU-REPOSITORIO.git
git push -u origin main
```


- [Mapa dos anexos integrados](docs/ANEXOS-INTEGRADOS.md)
- [Harness Engineering e agentes de processos](docs/HARNESS-ENGINEERING-ANNEXES.md)
- [Arquitetura de agentes WhatsApp](docs/WHATSAPP-AGENT-ARCHITECTURE.md)
- [Avaliação de adoção do WhatsApp LangChain](docs/WHATSAPP-LANGCHAIN-ADOPTION-REVIEW.md)
- [Arsenal de workflows avaliado](docs/ARSENAL-WORKFLOW-CATALOG.md)
- [Referência de ROAS e ofertas](docs/ROAS-ANALYTICS-REFERENCE.md)

## Contratos de execução

- [Política de execução limitada](docs/EXECUTION-POLICY.md): template, schema e validador local sem dependências.

- [Método de trabalho](docs/METODO.md)
- [Trilha de decisão e execução](docs/TRACE-CONTRACT.md)
- [Registro de decisões](docs/DECISOES.md)


## Padrões adicionais

- [Contratos de dados](docs/DATA-CONTRACTS.md): versionamento, qualidade e responsabilidades.
- [Compliance de conteúdo](docs/CONTENT-COMPLIANCE.md): direitos, plataformas e evidências.
- [Biblioteca de vozes](docs/VOICE-LIBRARY-STANDARD.md): perfis, amostras, licenças e auditoria.
