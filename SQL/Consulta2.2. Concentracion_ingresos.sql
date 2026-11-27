WITH ventas_cliente AS (
    SELECT
        c.id_cliente,
        c.nombre AS cliente,
        SUM(v.subtotal)::numeric AS ingresos
    FROM public.fact_ventas v
    JOIN public.dim_cliente c
        ON v.id_cliente = c.id_cliente
    GROUP BY c.id_cliente, c.nombre
)
SELECT
    ROW_NUMBER() OVER (
        ORDER BY ingresos DESC, id_cliente
    ) AS posicion,
    cliente,
    ROUND(ingresos, 2) AS ingresos,
    ROUND(
        100.0 * ingresos /
        NULLIF(SUM(ingresos) OVER (), 0),
        2
    ) AS porcentaje_individual,
    ROUND(
        100.0 * SUM(ingresos) OVER (
            ORDER BY ingresos DESC, id_cliente
            ROWS BETWEEN UNBOUNDED PRECEDING
            AND CURRENT ROW
        ) /
        NULLIF(SUM(ingresos) OVER (), 0),
        2
    ) AS porcentaje_acumulado
FROM ventas_cliente
ORDER BY posicion;