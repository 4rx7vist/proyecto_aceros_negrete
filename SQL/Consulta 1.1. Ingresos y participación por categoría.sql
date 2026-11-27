SELECT
    c.nombre_categoria AS categoria,
    COUNT(DISTINCT p.id_producto) AS productos,
    COALESCE(SUM(v.cantidad), 0) AS unidades_vendidas,
    ROUND(COALESCE(SUM(v.subtotal), 0)::numeric, 2)
        AS ingresos,
    ROUND(
        100.0 * COALESCE(SUM(v.subtotal), 0)::numeric /
        NULLIF(SUM(SUM(v.subtotal)) OVER ()::numeric, 0),
        2
    ) AS porcentaje_ingresos
FROM public.dim_categoria c
LEFT JOIN public.dim_producto p
    ON c.id_categoria = p.id_categoria
LEFT JOIN public.fact_ventas v
    ON p.id_producto = v.id_producto
GROUP BY c.id_categoria, c.nombre_categoria
ORDER BY ingresos DESC;