--
-- PostgreSQL database dump
--

BEGIN;

-- Dumped from database version 18.7 (3190d2f)
-- Dumped by pg_dump version 18.6

-- Started on 2026-11-25 22:40:54

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

SET default_table_access_method = heap;

--
-- TOC entry 220 (class 1259 OID 73750)
-- Name: dim_cliente; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.dim_cliente (
    id_cliente bigint NOT NULL,
    identificacion character varying(20),
    nombre character varying(250),
    direccion text,
    celular character varying(30),
    correo_electronico character varying(254),
    tipo_identificacion character varying(10)
);


--
-- TOC entry 219 (class 1259 OID 73749)
-- Name: dim_cliente_id_cliente_seq; Type: SEQUENCE; Schema: public; Owner: -
--

ALTER TABLE public.dim_cliente ALTER COLUMN id_cliente ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME public.dim_cliente_id_cliente_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- TOC entry 223 (class 1259 OID 73777)
-- Name: dim_fecha; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.dim_fecha (
    id_fecha integer NOT NULL,
    fecha date,
    dia integer,
    mes integer,
    anio integer
);


--
-- TOC entry 222 (class 1259 OID 73764)
-- Name: dim_producto; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.dim_producto (
    id_producto bigint NOT NULL,
    nombre_producto character varying(300)
);


--
-- TOC entry 221 (class 1259 OID 73763)
-- Name: dim_producto_id_producto_seq; Type: SEQUENCE; Schema: public; Owner: -
--

ALTER TABLE public.dim_producto ALTER COLUMN id_producto ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME public.dim_producto_id_producto_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- TOC entry 225 (class 1259 OID 73784)
-- Name: fact_ventas; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.fact_ventas (
    id_venta_detalle bigint NOT NULL,
    id_fecha integer,
    id_cliente bigint,
    id_producto bigint,
    serie character varying(20),
    fact character varying(30),
    aut_sri character varying(64),
    cantidad numeric(14,3),
    precio numeric(14,4),
    subtotal numeric(14,2),
    iva numeric(14,2),
    total numeric(14,2)
);

--
-- TOC entry 224 (class 1259 OID 73783)
-- Name: fact_ventas_id_venta_detalle_seq; Type: SEQUENCE; Schema: public; Owner: -
--

ALTER TABLE public.fact_ventas ALTER COLUMN id_venta_detalle ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME public.fact_ventas_id_venta_detalle_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- TOC entry 3286 (class 2606 OID 73757)
-- Name: dim_cliente dim_cliente_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.dim_cliente
    ADD CONSTRAINT dim_cliente_pkey PRIMARY KEY (id_cliente);


--
-- TOC entry 3290 (class 2606 OID 73782)
-- Name: dim_fecha dim_fecha_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.dim_fecha
    ADD CONSTRAINT dim_fecha_pkey PRIMARY KEY (id_fecha);


--
-- TOC entry 3288 (class 2606 OID 73771)
-- Name: dim_producto dim_producto_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.dim_producto
    ADD CONSTRAINT dim_producto_pkey PRIMARY KEY (id_producto);


--
-- TOC entry 3292 (class 2606 OID 73789)
-- Name: fact_ventas fact_ventas_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.fact_ventas
    ADD CONSTRAINT fact_ventas_pkey PRIMARY KEY (id_venta_detalle);


--
-- TOC entry 3293 (class 2606 OID 73795)
-- Name: fact_ventas fact_ventas_id_cliente_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.fact_ventas
    ADD CONSTRAINT fact_ventas_id_cliente_fkey FOREIGN KEY (id_cliente) REFERENCES public.dim_cliente(id_cliente);


--
-- TOC entry 3294 (class 2606 OID 73790)
-- Name: fact_ventas fact_ventas_id_fecha_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.fact_ventas
    ADD CONSTRAINT fact_ventas_id_fecha_fkey FOREIGN KEY (id_fecha) REFERENCES public.dim_fecha(id_fecha);


--
-- TOC entry 3295 (class 2606 OID 73800)
-- Name: fact_ventas fact_ventas_id_producto_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.fact_ventas
    ADD CONSTRAINT fact_ventas_id_producto_fkey FOREIGN KEY (id_producto) REFERENCES public.dim_producto(id_producto);


-- Completed on 2026-11-25 22:41:04

--
-- PostgreSQL database dump complete
--
COMMIT;
