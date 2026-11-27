SELECT
    f.anio,
    f.mes,
    TO_CHAR(MIN(f.fecha), 'YYYY-MM') AS periodo,
    COUNT(DISTINCT (v.serie, v.fact, v.aut_sri))
        AS numero_facturas,
    SUM(v.cantidad) AS unidades_vendidas,
    ROUND(SUM(v.subtotal)::numeric, 2) AS ingresos,
    ROUND(SUM(v.total)::numeric, 2) AS total_facturado
FROM public.fact_ventas v
JOIN public.dim_fecha f
    ON v.id_fecha = f.id_fecha
GROUP BY f.anio, f.mes
ORDER BY f.anio, f.mes;