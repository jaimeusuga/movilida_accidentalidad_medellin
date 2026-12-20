# Fase 2. Comprensión de los datos

## Entregable 1. Inventario y caracterización de fuentes

| Fuente | Ubicación | Formato | Período observado | Procedencia / responsable |
|---|---|---|---|---|
| Víctimas e incidentes viales de Medellín | `data/bronze/raw_csv/incidentes/Mede_Victimas_inci.csv` | CSV, separado por comas | 2014–2021; para el análisis se tomarán 2019–2021 | No identificado en el archivo local. |
| Clima histórico de Medellín | `data/bronze/raw_csv/clima/historical-weather-medellin.csv` | CSV, separado por comas | 2019–2024 | No identificado en el archivo local. |
| Festivos | `data/bronze/raw_csv/festivos/2019.csv`, `2020.csv`, `2021.csv` | CSV, separado por punto y coma | 2019–2021 | No identificado en los archivos locales. |

**Acceso:** archivos locales del repositorio. No se modifican en este entregable. La entidad proveedora y el responsable de publicación quedan pendientes de confirmar con las fuentes originales.

## Entregable 2. Diccionario de datos

Los nombres se conservan tal como aparecen en los encabezados originales. Los tipos son conceptuales; el formato CSV puede cargarlos inicialmente como texto.

### Víctimas e incidentes

| Campo | Descripción | Tipo conceptual |
|---|---|---|
| `Gravedad_victima` | Gravedad registrada de la víctima | Categórico |
| `Fecha_incidente` | Fecha del incidente | Fecha |
| `Hora_incidente` | Hora del incidente | Hora |
| `Clase_incidente` | Clase de incidente vial | Categórico |
| `Direccion_incidente` | Dirección reportada | Texto |
| `Sexo` | Sexo registrado de la víctima | Categórico |
| `Edad` | Edad de la víctima | Numérico |
| `Condicion` | Rol o condición de la víctima | Categórico |
| `Mes` | Mes del incidente | Categórico |
| `Dia` | Día de la semana | Categórico |
| `Num_dia` | Día del mes | Entero |
| `Hora` | Hora en formato numérico | Entero |
| `Grupo_edad` | Rango de edad | Categórico |
| `Año` | Año del incidente | Entero |
| `Radicado` | Identificador reportado del caso/incidente | Identificador |
| `Latitud`, `Longitud` | Coordenadas reportadas | Numérico |
| `Comuna`, `Barrio` | División territorial reportada | Categórico |

### Clima

| Campo | Descripción | Tipo conceptual |
|---|---|---|
| `Date (yyyy-mm-dd)` | Fecha de observación | Fecha |
| `Max_temperature (°C)`, `Min_temperature (°C)` | Temperaturas máxima y mínima | Numérico |
| `Rain (mm)` | Lluvia | Numérico |
| `Wind (km/h)` | Velocidad del viento | Numérico |
| `Description` | Descripción meteorológica | Texto/categórico |
| `City` | Ciudad reportada | Categórico |

### Festivos

| Campo | Descripción | Tipo conceptual |
|---|---|---|
| `fecha` | Fecha del festivo | Fecha |
| `nombre` | Nombre del festivo | Texto |
| `dia_semana` | Día de la semana | Categórico |
| `puente` | Indica si está marcado como puente | Categórico |

**Respaldo en código:** `notebooks/02_data_understanding.ipynb` lista los archivos, cuenta registros y columnas, y muestra encabezados y una pequeña muestra sin modificar los CSV.

## Entregable 3. Informe de perfilamiento

El informe de perfilamiento se genera en `notebooks/02_data_understanding.ipynb`. Resume frecuencias categóricas y estadísticas de edad para víctimas registradas en 2019–2021, además de variables numéricas del clima y conteos de festivos. Los valores se calculan desde los CSV sin modificar las fuentes.
### Resultado resumido (víctimas, 2019–2021)

- **77.279** registros con fecha válida: 31.876 en 2019, 23.676 en 2020 y 21.727 en 2021 (hasta septiembre).
- Gravedad: 76.662 heridos y 617 fallecidos.
- Clase más frecuente: choque (33.564); luego otro (13.666) y atropello (11.996).
- Condición más frecuente: motociclista (47.119). Grupo de edad más frecuente: 20–29 años (30.136).
- La edad tiene mediana de 30 años, promedio de 33,8 y máximo de 137, que requiere revisión.
- La Candelaria concentra más registros (12.363); 7.148 no tienen comuna informada.

Son frecuencias de víctimas registradas; no representan tasas de riesgo ni necesariamente incidentes únicos.

El notebook `notebooks/02_data_understanding.ipynb` contiene el c?digo que calcula y permite interpretar estas estad?sticas sin modificar los CSV originales.

## Entregable 4. An?lisis exploratorio (EDA)

El notebook explora los valores originales mediante frecuencias, tablas cruzadas y gr?ficos. No convierte, filtra, normaliza ni corrige datos.

### Hallazgos observados

- El archivo de v?ctimas/incidentes contiene **1.048.317 filas**; **812.474** tienen vac?os los campos categ?ricos y temporales revisados. Las frecuencias incluyen estas filas.
- Entre los valores registrados, la clase m?s frecuente es **Choque (103.383)**, seguida de **Otro (41.162)** y **Atropello (39.455)**. Se registran **233.894** casos con gravedad ?Heridos? y **1.949** con ?Muertos?.
- Por comuna, el mayor conteo registrado corresponde a **La Candelaria (36.985)**; 21.726 filas presentan el valor ?Sin Inf?.
- En la tabla cruzada clase?gravedad, choque registra 102.460 heridos y 923 muertos; atropello registra 38.554 heridos y 901 muertos.
- En clima, la descripci?n m?s frecuente es ?Ligeras precipitaciones? (675), seguida de ?Lluvias fuertes o moderadas? (594). La ciudad registrada es Medell?n en las 2.158 filas.

Estos conteos describen los registros del archivo completo que examina el EDA; no son tasas de riesgo ni necesariamente conteos de incidentes ?nicos. Las filas vac?as afectan las distribuciones y deben considerarse al interpretarlas.

## Entregable 5. Informe de calidad de los datos

El notebook `notebooks/02_data_understanding.ipynb` cuantifica vacíos, valores literales “Sin Inf”, duplicados exactos y variantes categóricas, sin modificar los archivos.

En víctimas/incidentes hay **1.048.317 filas**. La fecha, gravedad y la mayoría de campos principales están vacíos en **812.474 filas**; Edad está vacía en 812.982, Latitud y Longitud contienen “Sin Inf” en 20.845 cada una, y Comuna en 21.726. Se observan variantes textuales como “Sin Inf”/“Sin inf” y diferencias de mayúsculas en “Acompañante de motocicleta”. El conteo de duplicados exactos debe leerse con cautela porque incluye filas completamente vacías repetidas.

No se calculan valores atípicos numéricos: hacerlo requeriría convertir campos, operación excluida de esta fase. Los hallazgos quedan como observaciones para interpretar la confiabilidad de los análisis.

## Entregable 6. Matriz de compatibilidad e integracion

| Fuentes | Clave comun | Granularidad | Compatibilidad | Limite |
|---|---|---|---|---|
| Victimas/incidentes - clima | `Fecha_incidente` / `Date (yyyy-mm-dd)` | Victima / dia | Asociacion diaria posible; requiere agregacion para integrar. | Clima general de Medellin, sin detalle por incidente. |
| Victimas/incidentes - festivos | `Fecha_incidente` / `fecha` | Victima / festivo por dia | Asociacion diaria posible; requiere agregacion para integrar. | Festivos disponibles para 2019-2021. |
| Clima - festivos | `Date (yyyy-mm-dd)` / `fecha` | Dia / festivo por dia | Asociacion diaria posible. | Verificar cobertura y multiples registros por fecha. |

La fecha es la unica clave comun identificable. La integracion diaria es conceptualmente viable, pero no se ejecuta en esta fase. El codigo de respaldo y la matriz se encuentran en `notebooks/02_data_understanding.ipynb`.

## Entregable 7. Documento de hallazgos y limitaciones

### Hallazgos

- Los archivos contienen datos de victimas/incidentes, clima y festivos con campos y granularidades diferentes.
- En victimas/incidentes hay un volumen alto de filas vacias en los campos revisados, junto con valores literales `Sin Inf` y variantes de escritura.
- Choque es la clase de incidente mas frecuente entre los valores registrados; la comuna con mayor frecuencia observada es La Candelaria.
- La fecha es la clave comun identificable para evaluar asociaciones entre fuentes.

### Limitaciones

- Los resultados describen registros disponibles; no representan riesgo poblacional ni prueban causalidad.
- Las filas de victimas no equivalen necesariamente a incidentes unicos.
- Las fuentes tienen distinta granularidad y cobertura temporal; clima no tiene detalle por incidente o comuna.
- La inspeccion conserva valores originales. No se corrigieron vacios, categorias, fechas ni valores extremos.
- La procedencia institucional y responsables de publicacion no estan identificados en los archivos locales.
