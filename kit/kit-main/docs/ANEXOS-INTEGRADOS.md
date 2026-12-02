# Mapa dos anexos recebidos e decisões de adoção

| Anexo | Destino | Tratamento nesta revisão |
|---|---|---|
| `arsenal_da_comunidade-main.zip` | Kit | Catálogo de padrões; código não copiado sem auditoria/licença |
| `mat-analista-1.pdf` + `mat-analista-2.zip` | Kit | 8 agentes e 8 skills copiados para `.claude/`; guia mantido como referência |
| `contrato(1).pdf` | Kit, Biblr, Fitness | Princípios refletidos nos contratos existentes e no contrato de estimativa nutricional |
| Imagem do módulo 09 WhatsApp | Kit | Blueprint de webhook, Evolution API, RAG, debounce, buffer e papéis observer/interactor |
| `Projeto06-AgenteNutricionistacomn8n-JornadadeDados.docx` + JSON | Fitness | Especificação e template n8n sanitizado, inativo, com gate de confirmação ainda necessário |
| `Material 2.pdf` (Meu Estilo/HyperFrames) | Biblr | Avaliação de adoção; não instalar sem código, origem e diagnóstico |
| `Relatórios Inteligentes e Dinâmicos Data ROAS.docx` | Kit / futuro módulo de ofertas | Modelo de dados e métricas; não conectado a plataformas |
| `Material.txt` | Kit | Harness Engineering e fluxo de construção ligados aos padrões do Kit |
| `central.pdf` | Nenhum projeto | Currículo; excluído da integração técnica |

## O que está implementado nesta entrega

- Arquivos reais dos oito agentes e oito skills adicionados ao Kit.
- Blueprint WhatsApp documentado.
- Catálogo de padrões do Arsenal documentado com riscos de execução.
- Referência de ROAS documentada como módulo separado.
- Biblr recebeu uma avaliação explícita do HyperFrames como alternativa, sem substituir FFmpeg.
- Fitness recebeu especificação de ingestão de imagem e export n8n sanitizado/inativo.
- Credenciais e identificadores privados do JSON original foram removidos do template.

## O que ainda não está conectado

- Nenhuma instância Evolution API/WhatsApp foi conectada.
- Nenhuma credencial n8n, OpenAI, Google Sheets, Shopify ou plataforma de anúncios foi configurada.
- Nenhum instalador HyperFrames foi executado.
- O fluxo n8n requer confirmação humana antes do nó que grava a refeição.
- O ROAS ainda é especificação; precisa de projeto/credenciais/conectores próprios.


## Atualização 02/12/2026 — governança de execução e plugins

- Adicionado `docs/EXECUTION-POLICY.md`, template JSON, JSON Schema, validador local e skill `execution-audit`. A política é um contrato: cada aplicação precisa mapear os limites para controles reais e testar as condições de parada.
- Biblr 0.3.0 implementa o registry `vbp.renderers` API 1, com FFmpeg padrão, descoberta por entry points, allowlist e verificação independente do MP4. Three.js, HyperFrames e Blender seguem como alvos de integração, não plugins prontos.
- Fitness Manager 5.1.0-beta.9 mantém os limites e traces locais já implementados; apenas documenta o mapeamento para o contrato. Nenhuma nova stack de telemetria foi adicionada.

- Avaliado o ZIP `whatsapp-langchain-rhawk-fase_2.zip`: fila/debounce/lease/worker e LangGraph são referências arquiteturais; Twilio, PostgreSQL e código não foram integrados. Foram registrados riscos de assinatura incompleta, rotas admin sem autenticação, PII em logs, rate limit em memória e licença restrita. Ver `docs/WHATSAPP-LANGCHAIN-ADOPTION-REVIEW.md`.
