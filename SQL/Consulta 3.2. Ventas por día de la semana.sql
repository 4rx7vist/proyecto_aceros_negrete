SELECT
    EXTRACT(ISODOW FROM f.fecha) AS orden_dia,
    CASE EXTRACT(ISODOW FROM f.fecha)
        WHEN 1 THEN 'Lunes'
        WHEN 2 THEN 'Martes'
        WHEN 3 THEN 'Miércoles'
        WHEN 4 THEN 'Jueves'
        WHEN 5 THEN 'Viernes'
        WHEN 6 THEN 'Sábado'
        WHEN 7 THEN 'Domingo'
    END AS dia_semana,
    COUNT(DISTINCT f.fecha) AS dias_con_ventas,
    COUNT(DISTINCT (v.serie, v.fact, v.aut_sri))
        AS numero_facturas,
    SUM(v.cantidad) AS unidades_vendidas,
    ROUND(SUM(v.subtotal)::numeric, 2) AS ingresos,
    ROUND(
        SUM(v.subtotal)::numeric /
        NULLIF(COUNT(DISTINCT f.fecha), 0),
        2
    ) AS ingreso_promedio_diario,
    ROUND(
        100.0 * SUM(v.subtotal)::numeric /
        NULLIF(SUM(SUM(v.subtotal)) OVER ()::numeric, 0),
        2
    ) AS porcentaje_ingresos
FROM public.fact_ventas v
JOIN public.dim_fecha f
    ON v.id_fecha = f.id_fecha
GROUP BY EXTRACT(ISODOW FROM f.fecha)
ORDER BY orden_dia;