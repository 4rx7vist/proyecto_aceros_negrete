SELECT
    p.nombre_producto AS producto,
    c.nombre_categoria AS categoria,
    SUM(v.cantidad) AS unidades_vendidas,
    ROUND(SUM(v.subtotal)::numeric, 2) AS ingresos,
    ROUND(
        100.0 * SUM(v.subtotal)::numeric /
        NULLIF(SUM(SUM(v.subtotal)) OVER ()::numeric, 0),
        2
    ) AS porcentaje_ingresos
FROM public.fact_ventas v
JOIN public.dim_producto p
    ON v.id_producto = p.id_producto
JOIN public.dim_categoria c
    ON p.id_categoria = c.id_categoria
GROUP BY
    p.id_producto,
    p.nombre_producto,
    c.nombre_categoria
ORDER BY ingresos DESC
LIMIT 10;