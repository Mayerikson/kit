# Padrão de biblioteca de vozes

Cada perfil deve registrar:
- ID estável, idioma, papel narrativo, timbre, ritmo e direção de interpretação;
- texto de teste padronizado;
- amostras por provedor/modelo e metadados de geração;
- referência vencedora e transcrição exata;
- avaliação de naturalidade, emoção, aderência e limpeza;
- provedor, modelo, licença, retenção e custo estimado/confirmado;
- evidência de consentimento/direitos e canais autorizados.

A geração deve ser limitada por orçamento, número de chamadas, tamanho do texto,
tempo e concorrência. Não iniciar lotes pagos sem preço e limite configurados.
Seleção final exige revisão auditiva humana; modelo multimodal pode apoiar, não
inventar evidência de escuta.

Não imitar pessoa real sem autorização documentada. Personagens infantis devem
ser fictícios e não identificáveis; não usar áudio de criança real como molde sem
consentimento apropriado e base legal/contratual.


A biblioteca deve ficar em uma pasta compartilhada configurável, fora do Git,
para que múltiplos canais/projetos possam reutilizar o mesmo catálogo e as
referências autorizadas. Cada consumidor deve apontar para o mesmo caminho,
sem copiar arquivos manualmente.
