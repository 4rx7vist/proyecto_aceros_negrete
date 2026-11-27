**Escuela Politécnica Nacional**

<img src="media/image1.png" alt="Escudo de la Escuela Politécnica Nacional" width="193" />

**Implementación de una solución de inteligencia de negocios para el análisis de ventas y la toma de decisiones comerciales en Aceros Negrete**

**Business Intelligence**

**Grupo D**

**2026**

# Contenido

- [Introducción](#introduccion)
- [Objetivos](#objetivos)
- [Procedimiento](#procedimiento)
  - [Descripción del caso de negocio](#31-descripción-del-caso-de-negocio)
  - [Preguntas de negocio](#32-preguntas-de-negocio)
  - [Fuentes de datos](#33-análisis-de-las-fuentes-de-datos)
  - [Modelo dimensional y granularidad](#34-diseño-del-modelo-multidimensional)
  - [Implementación en PostgreSQL](#35-implementación-del-data-warehouse)
  - [Proceso ETL](#36-desarrollo-del-proceso-etl)
  - [Dashboard en Power BI](#37-implementación-del-dashboard-en-power-bi)
  - [Resultados comerciales y análisis OLAP](#38-resultados-comerciales-y-análisis-olap)
    - [Aplicación de operaciones OLAP](#381-aplicación-de-operaciones-olap)
  - [Insights y recomendaciones](#39-insights-y-recomendaciones)
- [Conclusiones](#conclusiones)
- [Referencias bibliográficas](#referencias-bibliograficas)

# Introduccion

Aceros Negrete es una empresa dedicada a la comercialización de materiales de construcción y productos destinados a trabajos de herrería, entre los cuales se encuentran varillas de acero, tubos metálicos, correas y cemento. Como parte de sus actividades comerciales, la empresa genera información relacionada con clientes, productos, categorías, ventas e inventario, la cual representa un recurso importante para conocer el comportamiento del negocio y mejorar la toma de decisiones.

Actualmente, la empresa gestiona su inventario mediante hojas de cálculo de Microsoft Excel y procedimientos manuales de registro, actualización y verificación de existencias. Esta metodología dificulta la consulta oportuna de información, incrementa el tiempo operativo y genera riesgos de desabastecimiento. Asimismo, la falta de herramientas de análisis limita el aprovechamiento de los registros históricos de ventas, dificultando la identificación de los productos que generan mayores ingresos, los clientes más representativos y los períodos de mayor actividad comercial. Estas limitaciones pueden ocasionar pérdidas de oportunidades de venta y dificultades en la planificación del abastecimiento.

Ante esta problemática, se propone una solución de inteligencia de negocios (Business Intelligence) para centralizar y analizar la información comercial. El proyecto reúne transformaciones en Pentaho Data Integration, un diseño de Data Warehouse en PostgreSQL basado en un modelo de tipo copo de nieve y un dashboard en Microsoft Power BI. El estado verificable de cada componente se detalla en el procedimiento.

El modelo incorpora las dimensiones de clientes, productos, categorías y tiempo, permitiendo analizar el comportamiento comercial desde diferentes perspectivas y facilitando la identificación de los productos y categorías que generan mayores ingresos para la empresa.

# Objetivos

## 2.1. Objetivo general

Implementar una solución de inteligencia de negocios (Business Intelligence) para la empresa Aceros Negrete, mediante el desarrollo de un proceso ETL, un Data Warehouse basado en un modelo multidimensional y un dashboard interactivo en Power BI, que permita analizar el comportamiento de las ventas desde las perspectivas de productos, clientes y tiempo, con la finalidad de responder a las preguntas de negocio y fortalecer la toma de decisiones basada en datos.

## 2.2. Objetivos específicos

- Identificar los requerimientos de información y las preguntas de negocio de Aceros Negrete, considerando sus necesidades de análisis comercial.

- Diseñar e implementar un modelo multidimensional de tipo copo de nieve en PostgreSQL que permita organizar la información de la extracción de los datos.

- Desarrollar y automatizar un proceso de extracción, transformación y carga de datos (ETL) mediante Pentaho Data Integration, garantizando la calidad, consistencia e integridad de la información.

- Identificar los productos que generan mayores ingresos, así como aquellos que presentan un menor volumen de ventas, para contribuir a la planificación comercial y del abastecimiento.

- Determinar los clientes que generan mayores ingresos y analizar el grado de concentración de las ventas en dichos clientes.

- Analizar el comportamiento temporal de las ventas por día de la semana, semana y mes, identificando tendencias y períodos de mayor actividad comercial.

- Desarrollar un dashboard interactivo en Power BI que permita visualizar los principales indicadores comerciales y responder a las preguntas de negocio planteadas.

# Procedimiento 

## 3.1. Descripción del caso de negocio

El caso de negocio de Aceros Negrete se centra en el análisis de las ventas de materiales de construcción y productos de herrería. La empresa dispone de información histórica relacionada con sus transacciones comerciales, clientes y productos; sin embargo, presenta limitaciones para transformar estos datos en información útil para la toma de decisiones.

Por esta razón, se establece como proceso de negocio principal el análisis de ventas, considerando tres perspectivas: productos comercializados, clientes compradores y comportamiento temporal de las transacciones.

Mediante la implementación de una solución de Business Intelligence, se busca identificar los productos que generan mayores ingresos, determinar los clientes más representativos y reconocer los períodos de mayor actividad comercial, contribuyendo a la planificación de ventas y abastecimiento de la empresa.

## 3.2. Preguntas de negocio

A partir de las necesidades identificadas en Aceros Negrete, se establecieron las siguientes preguntas de negocio, las cuales orientan el diseño del modelo multidimensional y la construcción del dashboard.

| **Pregunta de negocio**                                                                     | **Propósito**                                                                         |
|---------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------|
| ¿Qué productos y categorías generan la mayor parte de los ingresos y cuáles se venden poco? | Identificar los productos más representativos y aquellos con menor volumen de ventas. |
| ¿Quiénes son nuestros mejores clientes y qué tan concentradas están las ventas en ellos?    | Identificar clientes estratégicos y determinar el grado de dependencia comercial.     |
| ¿Cómo se comportan las ventas en el tiempo, por día de la semana, y cuándo se concentran?   | Identificar tendencias comerciales y períodos de mayor demanda.                       |

## 3.3. Análisis de las fuentes de datos

Las fuentes operativas son el registro de clientes y el detalle de ventas. La fuente de ventas incorpora una clasificación manual de productos por categoría, necesaria para el análisis comercial.

Durante el análisis de las fuentes de información se identificaron diferencias en las denominaciones de los productos, lo que dificultó su correspondencia con las categorías comerciales. Por esta razón, se realizó una revisión y clasificación manual de aquellos productos que no presentaban una coincidencia directa, permitiendo complementar la información disponible y facilitar el análisis de las ventas por categoría.

Esta actividad permitió enriquecer la dimensión de productos y establecer una clasificación comercial que facilita el análisis de los ingresos y las cantidades vendidas por categoría, respondiendo a las necesidades de información identificadas en Aceros Negrete.

**Fuente de datos de clientes**

| **Campo**              | **Descripción**                    |
|------------------------|------------------------------------|
| Nombre                 | Nombre o razón social del cliente. |
| Tipo de identificación | Tipo de documento del cliente.     |
| Identificación         | Número de cédula o RUC.            |
| Dirección              | Dirección registrada.              |
| Celular                | Número de contacto.                |
| Correo electrónico     | Correo registrado del cliente.     |

**Fuente de datos de ventas**

La fuente de ventas contiene la información transaccional necesaria para construir la tabla de hechos y obtener los indicadores comerciales. El archivo enriquecido añade el campo `CATEGORIA` a los campos siguientes.

| **Campo** | **Descripción**                         |
|-----------|-----------------------------------------|
| No        | Número de registro de venta.            |
| Fecha     | Fecha de realización de la transacción. |
| Serie     | Serie del comprobante.                  |
| Fact      | Número de factura.                      |
| Aut SRI   | Autorización del comprobante.           |
| RUC       | Identificación del comprador.           |
| Cliente   | Nombre del comprador.                   |
| Producto  | Nombre del producto vendido.            |
| Cantidad  | Cantidad de unidades vendidas.          |
| Precio    | Precio unitario del producto.           |
| Subtotal  | Importe antes de impuestos.             |
| IVA       | Impuesto aplicado a la venta.           |
| Total     | Importe total de la venta.              |
| Categoría | Clasificación comercial del producto en el archivo enriquecido. |

## 3.4. Diseño del modelo multidimensional

Para el desarrollo de la solución de inteligencia de negocios se seleccionó un modelo multidimensional de tipo copo de nieve, debido a que permite organizar la información comercial mediante una tabla de hechos central y dimensiones parcialmente normalizadas.

El modelo está conformado por las dimensiones Cliente, Producto, Fecha y Categoría. Las tres primeras se relacionan directamente con la tabla de hechos de ventas, mientras que la dimensión Categoría se relaciona con la dimensión Producto, estableciendo una jerarquía que permite analizar las ventas en diferentes niveles de detalle.

La separación de Categoría y Producto evita repetir el nombre de la categoría en cada línea de venta y permite agrupar productos sin duplicar los importes de la tabla de hechos. Esta estructura facilita el análisis de ingresos y cantidades por producto, categoría, cliente y período de tiempo.

### Definición de la granularidad

La granularidad establece el nivel de detalle con el cual se almacenan los registros dentro de la tabla de hechos.

Para el caso de Aceros Negrete, se definió una granularidad a nivel de detalle de venta, donde cada registro de la tabla fact_ventas representa una línea de venta de un producto dentro de un comprobante comercial, asociada a un cliente y una fecha determinada.

Se eligió este nivel porque la fuente registra varios productos por comprobante. Permite sumar cantidades, subtotales, impuestos y totales sin perder el detalle por producto; el precio unitario no debe sumarse. Para contar facturas se identifican comprobantes distintos mediante `serie`, `fact` y `aut_sri`, en lugar de contar líneas de venta.

### Identificación de dimensiones

Las dimensiones representan las diferentes perspectivas desde las cuales se analiza el proceso de negocio.

| **Dimensión** | **Descripción**                                                       | **Pregunta que responde**               |
|---------------|-----------------------------------------------------------------------|-----------------------------------------|
| dim_cliente   | Contiene la información descriptiva de los compradores.               | ¿Quién compró?                          |
| dim_producto  | Contiene los atributos descriptivos de los productos comercializados. | ¿Qué se vendió?                         |
| dim_categoria | Permite clasificar los productos según su categoría comercial.        | ¿A qué categoría pertenece el producto? |
| dim_fecha     | Contiene los atributos temporales de las transacciones.               | ¿Cuándo se vendió?                      |

Las dimensiones Cliente, Producto y Fecha se relacionan directamente con la tabla de hechos, mientras que la dimensión Categoría se relaciona indirectamente mediante la dimensión Producto.

### Identificación de hechos y medidas

Se definió la tabla fact_ventas como la tabla de hechos principal, encargada de almacenar los valores cuantitativos asociados a cada detalle de venta.

**Tabla de hechos: fact_ventas**

| **Medida** | **Descripción**              | **Tipo**   |
|------------|------------------------------|------------|
| Cantidad   | Número de unidades vendidas  | Aditiva    |
| Precio     | Precio unitario del producto | No aditiva |
| Subtotal   | Importe antes de impuestos   | Aditiva    |
| IVA        | Valor del impuesto           | Aditiva    |
| Total      | Importe incluido el impuesto | Aditiva    |

Adicionalmente, la tabla contiene claves foráneas que permiten establecer relaciones con las dimensiones de cliente, producto y fecha.

Los campos serie, fact y aut_sri corresponden a atributos degenerados que permiten identificar los comprobantes comerciales sin requerir una dimensión independiente.

### Matriz de Bus

La matriz de Bus permite identificar las dimensiones que intervienen en el análisis del proceso de negocio de ventas.

| **Proceso de negocio** | **Cliente** | **Producto** | **Categoría** | **Fecha** |
|------------------------|-------------|--------------|---------------|-----------|
| Ventas                 | X           | X            | X\*           | X         |

\*La dimensión Categoría participa indirectamente en el proceso de ventas mediante su relación con la dimensión Producto.

El modelo multidimensional se encuentra orientado a un único proceso de negocio, permitiendo analizar los indicadores comerciales desde las perspectivas de clientes, productos, categorías y tiempo.

### Esquema multidimensional resultante

El esquema multidimensional resultante corresponde a un modelo de tipo copo de nieve, compuesto por una tabla de hechos denominada fact_ventas y cuatro tablas de dimensiones.

Las dimensiones Cliente, Producto y Fecha mantienen una relación directa con la tabla de hechos, mientras que la dimensión Categoría se relaciona con la dimensión Producto mediante la clave foránea id_categoria.

El modelo permite organizar la información comercial, mantener la integridad referencial y facilitar el análisis de las ventas mediante diferentes niveles de agregación.

## 3.5. Implementación del Data Warehouse

La implementación documentada en PostgreSQL contiene las tablas `dim_cliente`, `dim_producto`, `dim_fecha` y `fact_ventas`. Usa claves primarias para cada tabla, identificadores autogenerados para clientes, productos y detalles de venta, y claves foráneas desde `fact_ventas` hacia las tres dimensiones presentes. Los importes y cantidades se almacenan como valores numéricos y la fecha como tipo `date`.

**Diferencia entre diseño e implementación documentada:** el modelo de copo de nieve requiere `dim_categoria` y `dim_producto.id_categoria`, pero estos elementos no constan en la definición de la base incluida en el proyecto. Por tanto, la implementación reproducible contiene únicamente tres dimensiones y la tabla de hechos. Antes de analizar categorías desde una base creada con esa definición, es necesario incorporar la dimensión, su relación con Producto y la carga correspondiente.

## 3.6. Desarrollo del proceso ETL

El proceso ETL se organiza en siete transformaciones para validar categorías, cargar clientes, fechas y productos, comprobar las claves dimensionales, cargar las ventas y verificar el resultado final.

### Extracción de datos

La extracción lee las hojas de clientes y ventas. Las rutas de entrada deben configurarse en el entorno donde se ejecute Pentaho.

### Transformación y limpieza de datos

La transformación de clientes limpia los textos, identifica registros únicos por identificación e inserta o actualiza `dim_cliente`. La transformación de ventas limpia y convierte campos, normaliza el RUC, consulta las claves de Cliente, Producto, Categoría y Fecha en PostgreSQL, verifica ventas existentes y separa los registros válidos de los que presentan inconsistencias.

### Carga de datos

Las transformaciones insertan o actualizan `dim_cliente`, `dim_fecha`, `dim_producto` y `fact_ventas`. La carga respeta las dependencias del modelo: primero procesa las dimensiones y luego incorpora las líneas de venta mediante sus claves foráneas.

### Ejecución y automatización

El Job `ACTUALIZAR_ACEROS_NEGRETE` automatiza la ejecución secuencial del ETL: valida las categorías, carga clientes, fechas y productos, comprueba las dimensiones, carga las ventas y verifica los registros. Cada etapa continúa únicamente si la anterior finaliza correctamente; ante una inconsistencia, el flujo se dirige a la salida de error. Además, el Job `VERIFICAR_ACEROS_NEGRETE` permite comprobar las ventas y sus referencias sin modificar la información almacenada.

### Validación de los datos cargados

Una vez completada la carga, se deben contrastar los registros leídos, rechazados y escritos en el log de Pentaho con los conteos e importes de PostgreSQL. La siguiente consulta permite obtener una primera comparación; sus resultados **no se han verificado** contra una instancia activa en esta revisión:

```sql
SELECT COUNT(*) AS lineas_venta,
       COUNT(DISTINCT (serie, fact, aut_sri)) AS facturas,
       ROUND(SUM(subtotal)::numeric, 2) AS ingresos_sin_iva
FROM public.fact_ventas;
```

También deben comprobarse claves dimensionales ausentes, duplicados de la línea de venta y diferencias frente al Excel de origen. Los valores de referencia calculados sobre ese Excel se presentan en la sección 3.8.

## 3.7. Implementación del dashboard en Power BI

El dashboard en Power BI presenta vistas de productos, categorías y clientes, además de las relaciones del modelo. El análisis OLAP añade seis páginas para explorar la información desde diferentes perspectivas; se describen en la sección 3.8.1. La conexión y actualización con una instancia activa de PostgreSQL no se probaron durante esta revisión.

Las dimensiones Cliente, Producto y Fecha se relacionan directamente con la tabla de hechos, mientras que la dimensión Categoría se relaciona con la dimensión Producto. Las relaciones presentan una cardinalidad uno a muchos, facilitando la propagación de filtros hacia los registros de ventas.

| **Tabla origen** | **Tabla destino** | **Campo de relación** | **Cardinalidad** |
|------------------|-------------------|-----------------------|------------------|
| dim_cliente      | fact_ventas       | id_cliente            | 1:N              |
| dim_producto     | fact_ventas       | id_producto           | 1:N              |
| dim_fecha        | fact_ventas       | id_fecha              | 1:N              |
| dim_categoria    | dim_producto      | id_categoria          | 1:N              |

Estas relaciones permiten aplicar filtros sobre las dimensiones y obtener los valores correspondientes de la tabla de hechos, facilitando el análisis comercial por cliente, producto, categoría y período de tiempo.

### Conexión con el Data Warehouse

La solución contempla el conector de PostgreSQL para incorporar las dimensiones y la tabla de hechos al modelo semántico de Power BI. Antes de actualizarlo desde una base creada con la definición entregada, debe resolverse la ausencia de `dim_categoria` y `dim_producto.id_categoria` indicada en la sección 3.5.

### Modelo de relaciones

Las relaciones uno a muchos de la tabla anterior permiten que los filtros de Cliente, Producto, Categoría y Fecha desglosen las medidas de ventas según la pregunta de negocio.

### Medidas e indicadores

Los indicadores comerciales se definen sobre las líneas de venta. En los resultados siguientes, **ingresos** significa `SUM(subtotal)`, es decir, ventas antes del IVA.

| **Indicador**             | **Descripción**                                                       |
|---------------------------|-----------------------------------------------------------------------|
| Ingresos sin IVA          | Importe de ventas antes de impuestos.                                 |
| Facturación total         | Importe total de ventas incluido el IVA.                              |
| Unidades vendidas         | Cantidad acumulada de productos vendidos.                             |
| Número de facturas        | Cantidad de comprobantes comerciales únicos.                          |
| Clientes compradores      | Número de clientes distintos que realizaron compras.                  |
| Participación de ingresos | Porcentaje de ingresos generado por un producto, categoría o cliente. |
| Ticket promedio           | Importe promedio por factura.                                         |

## 3.8. Resultados comerciales y análisis OLAP

**Fuente y método.** Los resultados de esta sección se recalcularon desde la hoja de ventas clasificada por categoría. Contiene **1.276 líneas de venta** del **5 de octubre al 6 de noviembre de 2026**; se identificaron **289 comprobantes**, **158 compradores**, **550 productos vendidos** y **27 categorías**. Se sumó `SUBTOTAL` como ingreso sin IVA: **USD 15.360,39**. Los compradores se agruparon por RUC y, cuando este faltaba, por nombre. Estas cifras **no se han contrastado con `fact_ventas` en PostgreSQL**.

### Productos y categorías

La categoría **Materiales Diversos** generó **USD 2.447,08 (15,93 %)**; le siguieron **Instalaciones y Acabados**, con **USD 2.381,82 (15,51 %)**, y **T. Cuadrada**, con **USD 2.154,36 (14,03 %)**. Juntas representaron **45,46 %** de los ingresos del período. El producto con mayor ingreso fue **VAR. CONSTRUCCION 12 UNIDAD**, con **USD 1.262,68 (8,22 %)**. Entre los de menor volumen figura **TORNILLO MILIMETRICO 4mm.**, con **una unidad** y **USD 0,09** de ingreso; una venta aislada no permite concluir por sí sola que el artículo deba retirarse.

### Clientes y concentración

Los **cinco compradores de mayor ingreso** aportaron **USD 4.802,52**, equivalentes al **31,27 %** del subtotal total; el primero concentró **10,10 %**. Esto permite identificar una cartera prioritaria para seguimiento comercial sin atribuir toda la facturación a un solo cliente.

### 3.8.1. Aplicación de operaciones OLAP

El análisis OLAP en Power BI contiene un resumen comercial y seis páginas dedicadas a operaciones multidimensionales. El modelo semántico relaciona Cliente, Producto, Categoría y Fecha con `fact_ventas`, y define medidas de ingresos sin IVA, unidades vendidas, facturas, clientes activos y ticket promedio. Estas operaciones cambian la perspectiva de consulta y los filtros; no modifican las líneas de venta.

#### 3.8.1.1. Roll-up

La página **01 Roll-up** usa la jerarquía `Año → Trimestre → Mes → Día` de `dim_fecha`. Un gráfico permite subir de ingresos diarios a totales mensuales, trimestrales o anuales, y una matriz muestra ingresos y unidades por año, trimestre y mes. La agregación ayuda a comparar diferentes niveles del calendario comercial.

![Página Roll-up con jerarquía temporal de ingresos y matriz de totales](media/olap/figura11-roll-up.png)

Figura 11. Aplicación de Roll-up mediante la agregación temporal de los ingresos.

#### 3.8.1.2. Drill-down

La página **02 Drill-down** presenta una jerarquía `Categoría → Producto` en un gráfico y una matriz. Al expandir una categoría se observan los productos que aportan sus ingresos, unidades y facturas. Esta operación responde a la primera pregunta de negocio: el análisis de la fuente sitúa a **Materiales Diversos** en **USD 2.447,08** y al producto **VAR. CONSTRUCCION 12 UNIDAD** en **USD 1.262,68** para todo el período.

![Página Drill-down con categorías expandibles para consultar productos](media/olap/figura12-drill-down.png)

Figura 12. Aplicación de Drill-down mediante el desglose de categorías y productos.

#### 3.8.1.3. Slice

La página **03 Slice** contiene un segmentador de categoría. Seleccionar, por ejemplo, **Materiales Diversos** restringe las tarjetas de ingresos, facturas y clientes activos, así como la evolución mensual y la tabla de clientes, a los productos de esa categoría. Así puede evaluarse un segmento comercial sin alterar el conjunto original.

![Página Slice con segmentador de categoría, indicadores y evolución mensual](media/olap/figura13-slice.png)

Figura 13. Página Slice con segmentador de categoría e indicadores vinculados.

#### 3.8.1.4. Dice

La página **04 Dice** combina segmentadores de **Categoría, Cliente y Año**. Los gráficos y tarjetas muestran solo el subconjunto seleccionado: ingresos, facturas, ticket promedio, unidades por categoría y producto, y evolución mensual. Por ejemplo, permite estudiar las compras de un cliente en un año para una categoría específica y comparar sus preferencias con otros segmentos.

![Página Dice con filtros de categoría, año y cliente](media/olap/figura14-dice.png)

Figura 14. Página Dice para combinar filtros de categoría, año y cliente.

#### 3.8.1.5. Pivot

La página **05 Pivot** contiene dos matrices con la misma medida de ingresos: una coloca categorías en filas y períodos en columnas; la otra coloca períodos en filas y categorías en columnas. El intercambio facilita comparar la contribución de cada categoría entre períodos sin cambiar los importes subyacentes.

![Página Pivot con dos matrices que intercambian categorías y períodos](media/olap/figura15-pivot.png)

Figura 15. Aplicación de Pivot mediante el intercambio de Categoría y Tiempo.

#### 3.8.1.6. Cube

La página **06 Cube** combina categorías en filas, año y trimestre en columnas, e ingresos y unidades vendidas como medidas. También permite filtrar por cliente y año. Los subtotales y el total general forman un **cubo lógico** en el modelo semántico de Power BI; el proyecto no incluye un servidor OLAP independiente.

![Página Cube con matriz de categorías por año y trimestre, ingresos y unidades](media/olap/figura16-cube.png)

Figura 16. Análisis multidimensional mediante Cube con categorías, clientes y períodos.

#### 3.8.1.7. Síntesis del análisis OLAP

| Operación | Aplicación en Aceros Negrete | Decisión que apoya |
|-----------|------------------------------|--------------------|
| Roll-up | Agregar ventas de día a mes, trimestre y año. | Planificar según la evolución temporal. |
| Drill-down | Desglosar categorías en productos. | Identificar artículos de mayor y menor contribución. |
| Slice | Seleccionar una categoría. | Evaluar un segmento comercial específico. |
| Dice | Combinar categoría, cliente y año. | Analizar patrones de compra de un subconjunto. |
| Pivot | Intercambiar categoría y período entre filas y columnas. | Comparar ingresos desde dos perspectivas. |
| Cube | Cruzar categoría, año y trimestre con ingresos y unidades. | Examinar simultáneamente varias dimensiones y medidas. |

La actualización del análisis OLAP desde PostgreSQL requiere incorporar la dimensión Categoría y su relación con Producto, según se explica en la sección 3.5. No se comprobaron los resultados mediante una actualización en vivo de Power BI.

## 3.9. Insights y recomendaciones

| Insight del período | Recomendación para Aceros Negrete |
|---------------------|-----------------------------------|
| Tres categorías concentran 45,46 % del ingreso. | Revisar disponibilidad y márgenes de esas categorías antes de ajustar compras o niveles mínimos de stock. |
| Cinco compradores generan 31,27 % del ingreso. | Dar seguimiento comercial a ese grupo y medir periódicamente la concentración para anticipar una posible pérdida de ventas. |
| Algunos productos registraron solo una unidad vendida. | Revisar su rotación en un período más largo y junto con existencias y margen antes de reducir el surtido. |

Estas recomendaciones son preliminares: el período analizado cubre unas cinco semanas y no incluye márgenes ni existencias actuales.

# Conclusiones

El análisis de ventas identifica categorías y productos de mayor ingreso y cuantifica la concentración de compradores. El modelo dimensional y el dashboard ofrecen una estructura para profundizar en estos resultados desde distintas perspectivas.

El Job implementado permite ejecutar de forma ordenada la validación, la carga de dimensiones y hechos, y la verificación final del Data Warehouse. Como control de calidad, los resultados de PostgreSQL deben conciliarse con las **1.276 líneas de venta** y los **USD 15.360,39** de la fuente antes de presentarlos como cifras verificadas.

# Referencias Bibliograficas

1.  Aceros Negrete. (s. f.). *Clientes* \[Conjunto de datos en Microsoft Excel de uso interno\].

2.  Aceros Negrete. (s. f.). *Ventas detalladas con producto* \[Conjunto de datos en Microsoft Excel de uso interno\].

3.  Caizapanta, E., Pallo, B., Sotomayor, A., & Torres, F. (2026). *Aceros Negrete: Modelo dimensional para Business Intelligence* \[Presentación académica\]. Escuela Politécnica Nacional.

4.  Microsoft. (s. f.-b). *Conector de Power Query para PostgreSQL*. Microsoft Learn.

5.  Microsoft. (s. f.-c). *Creación y administración de relaciones en Power BI Desktop*. Microsoft Learn.
