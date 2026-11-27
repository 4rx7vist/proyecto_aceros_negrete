**Escuela Politécnica Nacional**

<img src="media/image1.png" alt="Escudo de la Escuela Politécnica Nacional" width="193" />

**Implementación de una solución de inteligencia de negocios para el análisis de ventas y la toma de decisiones comerciales en Aceros Negrete**

**Business Intelligence**

**Grupo D**

**2026**

# **Contenido**

[Introduccion [3](#introduccion)](#introduccion)

[Objetivos [3](#objetivos)](#objetivos)

[2.1. Objetivo general [3](#objetivo-general)](#objetivo-general)

[2.2. Objetivos específicos [4](#objetivos-específicos)](#objetivos-específicos)

[Procedimiento [4](#procedimiento)](#procedimiento)

[3.1. Descripción del caso de negocio [4](#descripción-del-caso-de-negocio)](#descripción-del-caso-de-negocio)

[3.2. Preguntas de negocio [4](#preguntas-de-negocio)](#preguntas-de-negocio)

[3.3. Análisis de las fuentes de datos [5](#análisis-de-las-fuentes-de-datos)](#análisis-de-las-fuentes-de-datos)

[3.4. Diseño del modelo multidimensional [6](#diseño-del-modelo-multidimensional)](#diseño-del-modelo-multidimensional)

[Definición de la granularidad [7](#definición-de-la-granularidad)](#definición-de-la-granularidad)

[Identificación de dimensiones [7](#_Toc246528365)](#_Toc246528365)

[Identificación de hechos y medidas [7](#identificación-de-hechos-y-medidas)](#identificación-de-hechos-y-medidas)

[Matriz de Bus [8](#matriz-de-bus)](#matriz-de-bus)

[Esquema multidimensional resultante [8](#_Toc246528368)](#_Toc246528368)

[3.5. Implementación del Data Warehouse [8](#implementación-del-data-warehouse)](#implementación-del-data-warehouse)

[3.6. Desarrollo del proceso ETL [9](#desarrollo-del-proceso-etl)](#desarrollo-del-proceso-etl)

[Extracción de datos [9](#_Toc246528371)](#_Toc246528371)

[Transformación y limpieza de datos [9](#transformación-y-limpieza-de-datos)](#transformación-y-limpieza-de-datos)

[Carga de datos [9](#carga-de-datos)](#carga-de-datos)

[Automatización del proceso mediante Jobs [10](#automatización-del-proceso-mediante-jobs)](#automatización-del-proceso-mediante-jobs)

[Validación de los datos cargados [10](#_Toc246528375)](#_Toc246528375)

[3.7. Implementación del dashboard en Power BI [11](#implementación-del-dashboard-en-power-bi)](#implementación-del-dashboard-en-power-bi)

[Conexión con el Data Warehouse [11](#_Toc246528377)](#_Toc246528377)

[Modelo de relaciones [11](#modelo-de-relaciones)](#modelo-de-relaciones)

[Medidas e indicadores [12](#_Toc246528379)](#_Toc246528379)

[3.8. Resultados y respuestas a las preguntas de negocio [12](#resultados-y-respuestas-a-las-preguntas-de-negocio)](#resultados-y-respuestas-a-las-preguntas-de-negocio)

[Conclusiones [13](#conclusiones)](#conclusiones)

[Referencias Bibliograficas [14](#referencias-bibliograficas)](#referencias-bibliograficas)

[Anexos [14](#_Toc246528383)](#_Toc246528383)

# Introduccion

Aceros Negrete es una empresa dedicada a la comercialización de materiales de construcción y productos destinados a trabajos de herrería, entre los cuales se encuentran varillas de acero, tubos metálicos, correas y cemento. Como parte de sus actividades comerciales, la empresa genera información relacionada con clientes, productos, categorías, ventas e inventario, la cual representa un recurso importante para conocer el comportamiento del negocio y mejorar la toma de decisiones.

Actualmente, la empresa gestiona su inventario mediante hojas de cálculo de Microsoft Excel y procedimientos manuales de registro, actualización y verificación de existencias. Esta metodología dificulta la consulta oportuna de información, incrementa el tiempo operativo y genera riesgos de desabastecimiento. Asimismo, la falta de herramientas de análisis limita el aprovechamiento de los registros históricos de ventas, dificultando la identificación de los productos que generan mayores ingresos, los clientes más representativos y los períodos de mayor actividad comercial. Estas limitaciones pueden ocasionar pérdidas de oportunidades de venta y dificultades en la planificación del abastecimiento.

Ante esta problemática, se propone implementar una solución de inteligencia de negocios (Business Intelligence) que permita centralizar, procesar y analizar la información comercial de la empresa. Para ello, se desarrolla un proceso de extracción, transformación y carga de datos (ETL) mediante Pentaho Data Integration, un Data Warehouse en PostgreSQL basado en un modelo multidimensional de tipo copo de nieve y un dashboard interactivo en Microsoft Power BI.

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

Durante el análisis de las fuentes de información se identificaron diferencias en las denominaciones de los productos, lo que dificultó su correspondencia con las categorías comerciales. Por esta razón, se realizó una revisión y clasificación manual de aquellos productos que no presentaban una coincidencia directa, permitiendo complementar la información disponible y facilitar el análisis de las ventas por categoría.

Esta actividad permitió enriquecer la dimensión de productos y establecer una clasificación comercial que facilita el análisis de los ingresos y las cantidades vendidas por categoría, respondiendo a las necesidades de información identificadas en Aceros Negrete.

| **Campo**              | **Descripción**                    |
|------------------------|------------------------------------|
| Nombre                 | Nombre o razón social del cliente. |
| Tipo de identificación | Tipo de documento del cliente.     |
| Identificación         | Número de cédula o RUC.            |
| Dirección              | Dirección registrada.              |
| Celular                | Número de contacto.                |
| Correo electrónico     | Correo registrado del cliente.     |

**Fuente de datos de ventas**

La fuente de ventas contiene la información transaccional necesaria para construir la tabla de hechos y obtener los indicadores comerciales.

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

## 3.4. Diseño del modelo multidimensional

Para el desarrollo de la solución de inteligencia de negocios se seleccionó un modelo multidimensional de tipo copo de nieve, debido a que permite organizar la información comercial mediante una tabla de hechos central y dimensiones parcialmente normalizadas.

El modelo está conformado por las dimensiones Cliente, Producto, Fecha y Categoría. Las tres primeras se relacionan directamente con la tabla de hechos de ventas, mientras que la dimensión Categoría se relaciona con la dimensión Producto, estableciendo una jerarquía que permite analizar las ventas en diferentes niveles de detalle.

Esta estructura facilita el análisis de los ingresos y cantidades vendidas por producto, categoría, cliente y período de tiempo, permitiendo responder a las preguntas de negocio establecidas por Aceros Negrete.

### Definición de la granularidad

<span id="_Toc246528365" class="anchor"></span>La granularidad establece el nivel de detalle con el cual se almacenan los registros dentro de la tabla de hechos.

Para el caso de Aceros Negrete, se definió una granularidad a nivel de detalle de venta, donde cada registro de la tabla fact_ventas representa una línea de venta de un producto dentro de un comprobante comercial, asociada a un cliente y una fecha determinada.

Esta granularidad permite almacenar las cantidades, precios, subtotales, impuestos y valores totales correspondientes a cada producto vendido, facilitando el análisis individual y agregado de las ventas.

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

<span id="_Toc246528368" class="anchor"></span>\*La dimensión Categoría participa indirectamente en el proceso de ventas mediante su relación con la dimensión Producto.

El modelo multidimensional se encuentra orientado a un único proceso de negocio, permitiendo analizar los indicadores comerciales desde las perspectivas de clientes, productos, categorías y tiempo.

### Esquema multidimensional resultante

El esquema multidimensional resultante corresponde a un modelo de tipo copo de nieve, compuesto por una tabla de hechos denominada fact_ventas y cuatro tablas de dimensiones.

Las dimensiones Cliente, Producto y Fecha mantienen una relación directa con la tabla de hechos, mientras que la dimensión Categoría se relaciona con la dimensión Producto mediante la clave foránea id_categoria.

El modelo permite organizar la información comercial, mantener la integridad referencial y facilitar el análisis de las ventas mediante diferentes niveles de agregación.

![Esquema multidimensional de ventas con las dimensiones Cliente, Producto, Categoría y Fecha](media/image2.jpeg)

Figura 1. Esquema multidimensional resultante

## 3.5. Implementación del Data Warehouse

Para la implementación del Data Warehouse se utilizó PostgreSQL como sistema gestor de bases de datos relacional, alojado en un servidor remoto, debido a su capacidad para almacenar información estructurada y garantizar la integridad de los datos mediante restricciones y relaciones.

La implementación comprende la creación de cuatro tablas dimensionales y una tabla de hechos dentro de la base de datos, estableciendo claves primarias, claves foráneas y tipos de datos adecuados para cada atributo.

Las tablas dimensionales almacenan la información descriptiva de clientes, productos, categorías y fechas, mientras que la tabla de hechos concentra los registros transaccionales y las medidas utilizadas para el análisis comercial.

Esta estructura constituye la base de almacenamiento para los procesos ETL desarrollados mediante Pentaho Data Integration y para la posterior conexión con Microsoft Power BI.

La base de datos constituye la fuente de almacenamiento utilizada por los procesos ETL desarrollados mediante Pentaho Data Integration y por Microsoft Power BI para la generación de indicadores y visualizaciones comerciales.

## 3.6. Desarrollo del proceso ETL

<span id="_Toc246528371" class="anchor"></span>Como parte del enriquecimiento de la información comercial, se realizó un proceso complementario de clasificación de productos, mediante la revisión de sus denominaciones y la asignación de las categorías correspondientes. Esta actividad permitió establecer la relación entre los productos comercializados y su clasificación, facilitando el análisis de los ingresos y cantidades vendidas por categoría.

Posteriormente, se asignaron manualmente las categorías correspondientes y se estableció la relación entre las dimensiones Producto y Categoría mediante el identificador id_categoria. Esta actividad permitió preparar la información para el análisis comercial por grupos de productos.

### Extracción de datos

En la etapa de extracción se realiza la lectura de los archivos Excel correspondientes a clientes y ventas mediante los componentes de entrada de Pentaho Data Integration.

Durante este proceso se identifican los campos necesarios para la construcción del modelo multidimensional, considerando los atributos descriptivos de los clientes y productos, las fechas de las transacciones y las medidas comerciales.

### Transformación y limpieza de datos

La etapa de transformación tiene como finalidad adaptar los datos extraídos a la estructura definida en el Data Warehouse.

Las operaciones consideradas dentro del proceso de transformación son:

- Normalización de los formatos de fecha.

- Conversión de los campos a sus respectivos tipos de datos.

- Limpieza de espacios innecesarios en campos de texto.

- Validación de valores nulos y registros duplicados.

- Identificación de los productos y fechas correspondientes a las ventas.

- Búsqueda de claves dimensionales mediante operaciones de Database Lookup.

- Preparación de los registros para su incorporación a la tabla de hechos.

### Carga de datos

La etapa de carga consiste en incorporar los datos procesados a las tablas correspondientes del Data Warehouse en PostgreSQL desde el flujo de transformación de spoon.

Para este propósito, se organizaron dos transformaciones principales.

La carga debe realizarse respetando las dependencias del modelo multidimensional, de manera que los registros dimensionales estén disponibles antes de insertar los registros de la tabla de hechos y las dime

![Proceso ETL de limpieza de los datos de clientes en Pentaho](media/image3.png)

Figura 2. Proceso ETL de limpieza de datos para datos de cliente

![Proceso ETL de limpieza de los datos de ventas en Pentaho](media/image4.png)

Figura 3. Proceso ETL de limpieza de datos para datos de ventas

### Automatización del proceso mediante Jobs

<span id="_Toc246528375" class="anchor"></span>Con la finalidad de facilitar la actualización periódica de la información del Data Warehouse, se diseñó un Job en Pentaho Spoon, este job permite coordinar la ejecución secuencial de las dos transformaciones, comenzando con el procesamiento de clientes y continuando con el procesamiento de productos, fechas y ventas.

La automatización permite ejecutar el proceso desde un único punto y establecer rutas diferenciadas de finalización exitosa y gestión de errores.

**Observación técnica:** el archivo Job recuperado establece la secuencia entre las dos transformaciones, pero no garantiza por sí mismo el orden interno de carga de las dimensiones y los hechos de la segunda transformación. Tampoco establece una programación periódica activa. Estos aspectos deben verificarse antes de utilizarlo para actualizaciones recurrentes en la empresa.

### 

### Validación de los datos cargados

Para comprobar la correcta ejecución del proceso ETL, se establecen mecanismos de validación mediante los registros de ejecución de Pentaho y consultas SQL sobre PostgreSQL.

Los criterios de validación comprenden la cantidad de registros cargados, la ausencia de errores durante la ejecución, la integridad referencial entre las dimensiones y la tabla de hechos, y la correspondencia de los importes respecto a las fuentes originales.

Puedes utilizar las siguientes consultas para obtener las evidencias.

## 3.7. Implementación del dashboard en Power BI

<span id="_Toc246528377" class="anchor"></span>Dentro de Power BI se establecieron relaciones de cardinalidad uno a muchos (1:N), permitiendo que cada registro dimensional se encuentre asociado con múltiples registros de la tabla de hechos o de la dimensión correspondiente.

Las dimensiones Cliente, Producto y Fecha se relacionan directamente con la tabla de hechos, mientras que la dimensión Categoría se relaciona con la dimensión Producto. Las relaciones presentan una cardinalidad uno a muchos, facilitando la propagación de filtros hacia los registros de ventas.

| **Tabla origen** | **Tabla destino** | **Campo de relación** | **Cardinalidad** |
|------------------|-------------------|-----------------------|------------------|
| dim_cliente      | fact_ventas       | id_cliente            | 1:N              |
| dim_producto     | fact_ventas       | id_producto           | 1:N              |
| dim_fecha        | fact_ventas       | id_fecha              | 1:N              |
| dim_categoria    | dim_producto      | id_categoria          | 1:N              |

Estas relaciones permiten aplicar filtros sobre las dimensiones y obtener los valores correspondientes de la tabla de hechos, facilitando el análisis comercial por cliente, producto, categoría y período de tiempo.

### Conexión con el Data Warehouse

La conexión entre Power BI y el Data Warehouse se establece mediante el conector de PostgreSQL, utilizando los parámetros correspondientes al servidor y la base de datos.

Una vez establecida la conexión, se incorporan las tablas dimensionales y la tabla de hechos necesarias para construir el modelo semántico y realizar el análisis de la información comercial.

![Dashboard de ingresos por productos y categorías](media/image5.png)

Figura 4. Dashboard correspondiente a la Pregunta 1

![Dashboard del comportamiento de ventas por día de la semana](media/image6.png)

Figura 5. Dashboard correspondiente a la pregunta 3

### Modelo de relaciones

Dentro de Power BI se establecen relaciones de cardinalidad uno a muchos (1:N), permitiendo que cada registro dimensional se encuentre asociado con múltiples registros de la tabla de hechos.

| **Tabla origen** | **Tabla destino** | **Campo de relación** | **Cardinalidad** |
|------------------|-------------------|-----------------------|------------------|
| dim_cliente      | fact_ventas       | id_cliente            | 1:N              |
| dim_producto     | fact_ventas       | id_producto           | 1:N              |
| dim_fecha        | fact_ventas       | id_fecha              | 1:N              |

Las relaciones permiten que los filtros aplicados sobre las dimensiones se propaguen hacia la tabla de hechos, facilitando el análisis de los indicadores comerciales según los productos vendidos, los clientes compradores y los períodos de tiempo seleccionados.

![Modelo de relaciones entre las tablas del Data Warehouse en Power BI](media/image7.png)

<span id="_Toc246528379" class="anchor"></span>Figura 6. Esquema de relaciones planteado en Power BI

### Medidas e indicadores

- Para facilitar el análisis de las ventas se plantean indicadores clave de desempeño (KPI), orientados a medir el comportamiento comercial de Aceros Negrete.

| **Indicador**             | **Descripción**                                                       |
|---------------------------|-----------------------------------------------------------------------|
| Ingresos sin IVA          | Importe de ventas antes de impuestos.                                 |
| Facturación total         | Importe total de ventas incluido el IVA.                              |
| Unidades vendidas         | Cantidad acumulada de productos vendidos.                             |
| Número de facturas        | Cantidad de comprobantes comerciales únicos.                          |
| Clientes compradores      | Número de clientes distintos que realizaron compras.                  |
| Participación de ingresos | Porcentaje de ingresos generado por un producto, categoría o cliente. |
| Ticket promedio           | Importe promedio por factura.                                         |

## 3.8. Resultados y respuestas a las preguntas de negocio

En este apartado se presentan los resultados obtenidos mediante el análisis de la información comercial almacenada en el Data Warehouse y visualizada en Power BI.

**Análisis de productos y categorías**

Pregunta de negocio: **¿Qué productos y categorías generan la mayor parte de los ingresos y cuáles se venden poco?**

Mediante el análisis de los ingresos y las cantidades vendidas por producto y categoría, se busca identificar los artículos con mayor participación comercial, así como aquellos que presentan un menor volumen de ventas.

Estos resultados permiten orientar las decisiones relacionadas con la priorización de productos, planificación de compras y abastecimiento.

Resultados pendientes de incorporar: nombre del producto más vendido, categoría con mayores ingresos, porcentaje de participación y productos con menor volumen de ventas.

**Análisis de clientes**

Pregunta de negocio: **¿Quiénes son nuestros mejores clientes y qué tan concentradas están las ventas en ellos?**

Mediante el análisis de los ingresos generados por cada cliente, se busca identificar a los compradores más representativos para la empresa y determinar el porcentaje de ingresos concentrado en un grupo reducido de clientes.

Esta información permite identificar clientes estratégicos, orientar acciones de fidelización y evaluar el grado de dependencia comercial de la empresa.

Resultados pendientes de incorporar: clientes con mayores ingresos, importe generado y porcentaje de concentración de ventas.

**Análisis temporal de ventas**

Pregunta de negocio: **¿Cómo se comportan las ventas en el tiempo, por día de la semana, y cuándo se concentran?**

El análisis temporal permite evaluar la evolución de las ventas durante los períodos registrados, identificando fluctuaciones, tendencias y momentos de mayor actividad comercial.

Esta información contribuye a la planificación de recursos, compras y estrategias comerciales de acuerdo con el comportamiento de la demanda.

Resultados pendientes de incorporar: mes con mayores ingresos, semana de mayor actividad, día de la semana más representativo y comportamiento general de las ventas.

# Conclusiones

El desarrollo de la solución de inteligencia de negocios para Aceros Negrete permitió abordar la necesidad de aprovechar la información histórica de ventas para mejorar la toma de decisiones comerciales. Mediante la centralización de los datos en un Data Warehouse y la automatización del proceso de extracción, transformación y carga, se estableció una alternativa a la consulta manual de archivos Excel, facilitando el acceso a información organizada y reduciendo la necesidad de realizar análisis manuales.

La implementación del dashboard en Power BI proporciona a la empresa una herramienta para identificar los productos y categorías que generan mayores ingresos, así como aquellos que presentan un menor volumen de ventas. Esta información resulta especialmente útil para orientar las decisiones de compra, priorizar el abastecimiento de productos de mayor demanda y evitar destinar recursos innecesarios a productos con menor movimiento comercial.

Asimismo, el análisis de clientes permite identificar a los compradores más representativos y evaluar la concentración de los ingresos, proporcionando información para establecer estrategias de fidelización y reconocer posibles riesgos de dependencia comercial. Por otra parte, el análisis temporal de las ventas facilita la identificación de los días, semanas y meses de mayor actividad, contribuyendo a una mejor planificación de las compras y los recursos operativos de la empresa.

Finalmente, la solución desarrollada permite que Aceros Negrete aproveche sus propios datos como un recurso estratégico, pasando de una gestión principalmente manual a un enfoque de toma de decisiones basado en información comercial. Aunque el alcance actual se concentra en el análisis de ventas, el modelo implementado establece una base para incorporar posteriormente información de existencias, alertas de stock mínimo y necesidades de reabastecimiento, contribuyendo a resolver de manera progresiva la problemática original del negocio.

# Referencias Bibliograficas

1.  Aceros Negrete. (s. f.). *Clientes* \[Conjunto de datos en Microsoft Excel de uso interno\].

2.  Aceros Negrete. (s. f.). *Ventas detalladas con producto* \[Conjunto de datos en Microsoft Excel de uso interno\].

3.  Caizapanta, E., Pallo, B., Sotomayor, A., & Torres, F. (2026). *Aceros Negrete: Modelo dimensional para Business Intelligence* \[Presentación académica\]. Escuela Politécnica Nacional.

4.  Microsoft. (s. f.-b). *Conector de Power Query para PostgreSQL*. Microsoft Learn. [https://learn.microsoft.com/es-es/power-query/connectors/postgresql](https://learn.microsoft.com/es-es/power-query/connectors/postgresql?utm_source=chatgpt.com)

5.  Microsoft. (s. f.-c). *Creación y administración de relaciones en Power BI Desktop*. Microsoft Learn. [https://learn.microsoft.com/es-es/power-bi/transform-model/desktop-create-and-manage-relationships](https://learn.microsoft.com/es-es/power-bi/transform-model/desktop-create-and-manage-relationships?utm_source=chatgpt.com)

# 

# Anexos

![Informe de Power BI con categorías de productos](media/image8.png)

Figura 7. Implementación de categorías con mayor generalización dentro del informe en productos y categorías

![Informe de Power BI con categorías y productos en octubre](media/image9.png)

Figura 8. Implementación de categorías y productos en los primeros meses de octubre

![Informe de Power BI con mejores clientes y ventas acumuladas](media/image10.png)

Figura 9. Implementación de mejores clientes y total de ventas acumulados en los primeros meses de octubre

![Informe de Power BI con el comportamiento de ventas en octubre](media/image11.png)

Figura 10. Implementación del comportamiento de ventas en los primeros meses de octubre
