-- Eu criei este schema para estudar a Moriá com dados SIMULADOS.
-- Nada aqui é venda real. Preços reais de 05/12/2026, custos estimados.
CREATE SCHEMA IF NOT EXISTS workspace.moria;

CREATE TABLE IF NOT EXISTS workspace.moria.clientes_simulados (
  cliente_id STRING, nome_simulado STRING, canal STRING,
  bairro_ou_local STRING, origem STRING, treina STRING,
  data_cadastro DATE, simulado STRING
);
CREATE TABLE IF NOT EXISTS workspace.moria.produtos (
  produto_id STRING, produto STRING, preco_real_2026_12_05 DOUBLE,
  custo_unitario_estimado DOUBLE, categoria STRING, simulado STRING
);
CREATE TABLE IF NOT EXISTS workspace.moria.pedidos_simulados (
  pedido_id STRING, data DATE, dia_semana STRING, cliente_id STRING,
  canal STRING, subtotal DOUBLE, entrega DOUBLE, total DOUBLE,
  custo_estimado DOUBLE, margem_estimada DOUBLE, pagamento STRING, simulado STRING
);
CREATE TABLE IF NOT EXISTS workspace.moria.itens_pedido_simulados (
  pedido_id STRING, data DATE, produto_id STRING, produto STRING,
  quantidade INT, preco_unitario DOUBLE, receita DOUBLE,
  custo_estimado DOUBLE, simulado STRING
);
CREATE TABLE IF NOT EXISTS workspace.moria.custos_fornada_simulados (
  data DATE, fornada STRING, ingredientes_estimado DOUBLE,
  embalagem_estimado DOUBLE, gas_energia_estimado DOUBLE, simulado STRING
);
-- Eu subo os CSVs de dados/ para estas tabelas (Upload no Databricks ou COPY INTO).
