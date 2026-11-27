SELECT
    c.id_cliente,
    c.nombre AS cliente,
    COUNT(DISTINCT (v.serie, v.fact, v.aut_sri))
        AS numero_compras,
    SUM(v.cantidad) AS unidades_compradas,
    ROUND(SUM(v.subtotal)::numeric, 2) AS ingresos,
    ROUND(
        SUM(v.subtotal)::numeric /
        NULLIF(
            COUNT(DISTINCT (v.serie, v.fact, v.aut_sri)), 0
        ), 2
    ) AS ticket_promedio,
    ROUND(
        100.0 * SUM(v.subtotal)::numeric /
        NULLIF(SUM(SUM(v.subtotal)) OVER ()::numeric, 0),
        2
    ) AS porcentaje_ingresos
FROM public.fact_ventas v
JOIN public.dim_cliente c
    ON v.id_cliente = c.id_cliente
GROUP BY c.id_cliente, c.nombre
ORDER BY ingresos DESC
LIMIT 10;