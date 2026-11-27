SELECT
    f.fecha,
    COUNT(DISTINCT (v.serie, v.fact, v.aut_sri))
        AS numero_facturas,
    SUM(v.cantidad) AS unidades_vendidas,
    ROUND(SUM(v.subtotal)::numeric, 2) AS ingresos
FROM public.fact_ventas v
JOIN public.dim_fecha f
    ON v.id_fecha = f.id_fecha
GROUP BY f.fecha
ORDER BY ingresos DESC
LIMIT 10;