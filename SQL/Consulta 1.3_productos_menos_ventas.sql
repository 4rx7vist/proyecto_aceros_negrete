SELECT
    p.nombre_producto AS producto,
    c.nombre_categoria AS categoria,
    COALESCE(SUM(v.cantidad), 0) AS unidades_vendidas,
    ROUND(COALESCE(SUM(v.subtotal), 0)::numeric, 2)
        AS ingresos
FROM public.dim_producto p
JOIN public.dim_categoria c
    ON p.id_categoria = c.id_categoria
LEFT JOIN public.fact_ventas v
    ON p.id_producto = v.id_producto
GROUP BY
    p.id_producto,
    p.nombre_producto,
    c.nombre_categoria
ORDER BY unidades_vendidas ASC, ingresos ASC
LIMIT 10;