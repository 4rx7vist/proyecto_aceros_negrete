CREATE OR REPLACE VIEW public.vw_ventas_olap AS
SELECT
    fv.id_venta_detalle,

    -- Dimension tiempo
    df.anio,
    df.mes,
    df.dia,
    df.fecha,

    -- Dimension producto
    dc.id_categoria,
    dc.nombre_categoria AS categoria,
    dp.id_producto,
    dp.nombre_producto AS producto,

    -- Dimension cliente
    cl.id_cliente,
    cl.nombre AS cliente,

    -- Medidas
    fv.cantidad,
    fv.precio,
    fv.subtotal

FROM public.fact_ventas fv

LEFT JOIN public.dim_fecha df
    ON fv.id_fecha = df.id_fecha

LEFT JOIN public.dim_cliente cl
    ON fv.id_cliente = cl.id_cliente

LEFT JOIN public.dim_producto dp
    ON fv.id_producto = dp.id_producto

LEFT JOIN public.dim_categoria dc
    ON dp.id_categoria = dc.id_categoria;