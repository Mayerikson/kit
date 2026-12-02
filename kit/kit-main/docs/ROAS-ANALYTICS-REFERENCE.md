# Referência de inteligência de ofertas e ROAS

## Fonte anexada

O material `Relatórios Inteligentes e Dinâmicos Data ROAS` descreve o painel
Looker Studio Jarvis Data ROAS e informa integrações com Shopify, WooCommerce,
Google Ads, Google Merchant, Pinterest, Facebook Ads, TikTok Ads e GA4.
A fonte ressalta que preço de custo, taxas e impostos precisam ser cadastrados
corretamente na Shopify para melhorar a precisão do painel.

## Modelo de dados mínimo proposto

- Produto: SKU, preço de venda, custo unitário, moeda, período de vigência.
- Pedido: ID externo, data, status, receita bruta, descontos, reembolsos.
- Custos variáveis: taxas de pagamento, impostos, frete subsidiado e custo de
  aquisição, cada um com fonte e regra de cálculo.
- Campanha: plataforma, conta, campanha, conjunto/grupo, anúncio, janela de
  atribuição e gasto.
- Conversão: evento, valor, moeda, origem, timestamp e identificador deduplicável.

## Métricas

- ROAS = receita atribuída / gasto de mídia.
- Margem de contribuição estimada = receita líquida − custo do produto − taxas
  variáveis − impostos variáveis − frete subsidiado − gasto de mídia.
- CAC = gasto de aquisição / novos clientes atribuídos, quando houver dado confiável.

Não misturar ROAS de plataforma com margem ou lucro. Cada métrica deve declarar
janela de atribuição, moeda, fuso, fonte e política de deduplicação.

## Decisão arquitetural

Este material não pertence diretamente ao Biblr ou ao Fitness Manager. Deve ser
usado como especificação de um módulo/projeto de inteligência de ofertas e
anúncios, com conectores independentes e contratos versionados. Nenhum conector
ou painel foi ativado nesta entrega.
