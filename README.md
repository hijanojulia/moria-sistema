# Moriá em dados

Eu fiz esse sistema para analisar minha própria doceria, a Moriá (@moria.americana), em um cenário simulado em que as vendas já cresceram. Nesse cenário, eu estudo minha capacidade de entrega em Americana e Campinas e as tendências sazonais dos pedidos. Eu criei o projeto para mostrar meu trabalho com dados e também a Moriá.

**Tudo aqui é dado simulado para estudo.** Eu não estou mostrando venda real. Eu usei meus preços reais de 05/12/2026 (Intenso R$15, Kit 4 R$46), minhas fornadas de terça e sexta e meus canais Americana e KaBuM!, e simulei 6 meses de pedidos com semente fixa.

## O que eu construí

- `gerar_dados_simulados.py` — eu gero clientes, produtos, pedidos, itens e custos simulados, sempre do mesmo jeito.
- `dados/` — meus dados simulados: `clientes_simulados.csv`, `produtos.csv`, `pedidos_simulados.csv`, `itens_pedido_simulados.csv`, `custos_fornada_simulados.csv` e `insights_simulados.json`.
- `sql/01_schema_moria_databricks.sql` — eu crio o schema `workspace.moria` no Databricks.
- `sql/02_analises.sql` — eu analiso ticket, recompra, margem, fornada e canal.
- `DECISOES.md` — minhas decisões e premissas da simulação.
- `index.html` — meu painel terracota e creme com os resultados da simulação.

## O que eu aprendi simulando

- Eu simulei 973 pedidos em 52 fornadas, ticket médio de R$ 45,76 e recompra de 55,2%.
- Meu Kit 4 puxa a receita simulada mesmo vendendo menos unidades que o Intenso.
- Sexta vende mais que terça na minha simulação.

Veja minhas decisões em [DECISOES.md](DECISOES.md).
