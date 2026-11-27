WITH ventas_cliente AS (
    SELECT
        id_cliente,
        SUM(subtotal)::numeric AS ingresos
    FROM public.fact_ventas
    GROUP BY id_cliente
),
ranking AS (
    SELECT
        id_cliente,
        ingresos,
        ROW_NUMBER() OVER (
            ORDER BY ingresos DESC, id_cliente
        ) AS posicion
    FROM ventas_cliente
)
SELECT
    COUNT(*) AS clientes_activos,
    ROUND(SUM(ingresos), 2) AS ingresos_totales,
    ROUND(
        SUM(ingresos) FILTER (WHERE posicion <= 5), 2
    ) AS ingresos_top_5,
    ROUND(
        100.0 *
        SUM(ingresos) FILTER (WHERE posicion <= 5) /
        NULLIF(SUM(ingresos), 0),
        2
    ) AS concentracion_top_5
FROM ranking;