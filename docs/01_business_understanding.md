# Comprensión del negocio

## Contexto

La accidentalidad vial afecta la movilidad y la seguridad de las personas en Medellín.
Este proyecto busca analizar los incidentes registrados mediante datos históricos de
víctimas, complementarlos con información climática y calendarios festivos, y
transformar esa información en resultados útiles para identificar patrones temporales,
geográficos y contextuales.

El proyecto seguirá una arquitectura medallón:

- **Bronze:** conservación de los datos fuente y trazabilidad de origen.
- **Silver:** limpieza, normalización e integración de las fuentes.
- **Gold:** información agregada preparada para análisis y visualización.

## Objetivo

Identificar cuándo y dónde ocurren los incidentes de movilidad con mayor frecuencia,
como se distribuyen por tipo y gravedad, y si existen patrones asociados al clima y
a los días festivos.

El análisis debe apoyar decisiones orientadas a prevención, planificación y
asignación de recursos, sin presentar las asociaciones encontradas como relaciones
causales.

## Preguntas de análisis

- ¿Qué periodos presentan mayor concentración de incidentes?
- ¿Qué comunas y barrios registran mayor número de casos?
- ¿Qué clases y niveles de gravedad son más frecuentes?
- ¿Existen diferencias entre días festivos y días normales?
- ¿La lluvia o otras condiciones climáticas muestran patrones relacionados con la
  accidentalidad?

## Fuentes utilizadas

- **Incidentes de movilidad:** permite analizar fechas, horarios, gravedad, clase,
  ubicación, sexo, edad y condición de las víctimas.
- **Clima:** aporta temperatura, precipitación, viento y descripción diaria del
  estado atmosférico en Medellín.
- **Festivos:** permite incorporar el contexto de días festivos y puentes.

## Alcance inicial

La primera entrega será un análisis descriptivo agregado a nivel diario. También
se podrán incluir análisis por hora, comuna, clase de incidente y gravedad.

No se realizará inicialmente un modelo predictivo ni se establecerán causas
definitivas de los incidentes.

## Criterios de éxito

- Las fuentes quedan integradas por una fecha común.
- Los datos se normalizan y pueden reproducirse mediante los scripts del proyecto.
- Se pueden obtener tendencias temporales y geográficas.
- Los resultados se presentan con su alcance y limitaciones.
- Las agregaciones permiten separar incidentes, víctimas y dimensiones contextuales
  sin confundirlas.

## Supuestos y limitaciones

- Cada fila de incidentes representa una víctima o un registro de víctima dentro de
  un incidente, por lo que el conteo debe validar posibles repeticiones por
  radicado.
- La información climática corresponde a Medellín y debe relacionarse por fecha.
- La disponibilidad temporal de las fuentes puede diferir.
- Los datos históricos no representan automáticamente el riesgo actual.
- Las relaciones observadas pueden estar influenciadas por variables no disponibles
  en el proyecto.

## Entregables esperados

1. Datos Bronze trazables y conservados como Parquet.
2. Datos Silver limpios y normalizados.
3. Una tabla Gold diaria integrada con incidentes y contexto climático y festivo.
4. Resultados descriptivos y visualizaciones que respondan las preguntas iniciales.