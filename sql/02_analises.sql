-- Análises que eu faço nos dados SIMULADOS da Moriá

-- 1. Ticket médio e receita por mês
SELECT date_trunc('month', data) AS mes, COUNT(*) AS pedidos,
       ROUND(SUM(subtotal),2) AS receita_simulada,
       ROUND(AVG(subtotal),2) AS ticket_medio
FROM workspace.moria.pedidos_simulados GROUP BY 1 ORDER BY 1;

-- 2. Recompra: quantas clientes voltam
SELECT pedidos_por_cliente, COUNT(*) AS clientes FROM (
  SELECT cliente_id, COUNT(*) AS pedidos_por_cliente
  FROM workspace.moria.pedidos_simulados GROUP BY 1
) GROUP BY 1 ORDER BY 1;

-- 3. Margem bruta estimada por produto (antes da minha mão de obra)
SELECT produto, SUM(quantidade) AS unidades, ROUND(SUM(receita),2) AS receita,
       ROUND(SUM(receita-custo_estimado),2) AS margem_bruta_estimada
FROM workspace.moria.itens_pedido_simulados GROUP BY 1 ORDER BY receita DESC;

-- 4. Fornada: terça x sexta
SELECT dia_semana, COUNT(*) AS pedidos, ROUND(AVG(subtotal),2) AS ticket_medio,
       ROUND(SUM(subtotal),2) AS receita_simulada
FROM workspace.moria.pedidos_simulados GROUP BY 1;

-- 5. Canal: Americana x KaBuM!
SELECT canal, COUNT(*) AS pedidos, ROUND(AVG(subtotal),2) AS ticket_medio,
       ROUND(SUM(margem_estimada),2) AS margem_estimada
FROM workspace.moria.pedidos_simulados GROUP BY 1;

-- 6. Quanto falta para minha meta de R$ 1.000 de lucro no mês (simulação)
SELECT date_trunc('month', data) AS mes,
       ROUND(SUM(margem_estimada),2) AS margem_mes,
       ROUND(SUM(margem_estimada)-1000,2) AS acima_da_meta
FROM workspace.moria.pedidos_simulados GROUP BY 1 ORDER BY 1;
