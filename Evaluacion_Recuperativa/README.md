# Evaluación Recuperativa Big Data - Caso A

## Descripción

En este trabajo se obtuvieron datos de aeronaves desde una API pública. Luego se guardaron en HDFS y se utilizó Hive para realizar las consultas solicitadas en la evaluación.

## 1. Obtención de datos

Se utilizó la API de adsb.lol para obtener información de aeronaves.

El programa realizó 30 consultas automáticas, dejando 10 segundos entre cada una. Los datos se guardaron en formato JSONL y se agregó el campo `now` a cada registro.

En total se obtuvieron 144 observaciones.

## 2. Almacenamiento en HDFS

El archivo se guardó en la siguiente ruta:

`/user/ubuntu/evaluacion_recuperativa/datos/aeronaves.jsonl`

## 3. Uso de Hive

Se creó una tabla externa en Hive para consultar los datos almacenados en HDFS.

Los archivos utilizados fueron:

- `captura.py`: realiza las consultas a la API.
- `crear_tabla.hql`: crea la tabla en Hive.
- `indicadores.hql`: contiene las consultas de los indicadores.

## 4. Resultados

### Indicador 1: Cantidad de aeronaves por altitud

| Rango | Cantidad |
|---|---:|
| Ground | 0 |
| Baja | 59 |
| Media | 48 |
| Alta | 37 |
| Total | 144 |

### Indicador 2: Velocidad promedio por altitud

| Rango | Velocidad promedio |
|---|---:|
| Baja | 160,49 nudos |
| Media | 346,50 nudos |
| Alta | 429,98 nudos |

## 5. Conclusión

Con este trabajo pude obtener datos desde una API, almacenarlos en HDFS y trabajar con Hive para realizar las consultas. Finalmente, obtuve los resultados de los dos indicadores solicitados en la evaluación.
EOFcd ~/Evaluacion_Recuperativa

cat > README.md <<'EOF'
# Evaluación Recuperativa Big Data - Caso A

## Descripción

En este trabajo se obtuvieron datos de aeronaves desde una API pública. Luego se guardaron en HDFS y se utilizó Hive para realizar las consultas solicitadas en la evaluación.

## 1. Obtención de datos

Se utilizó la API de adsb.lol para obtener información de aeronaves.

El programa realizó 30 consultas automáticas, dejando 10 segundos entre cada una. Los datos se guardaron en formato JSONL y se agregó el campo `now` a cada registro.

En total se obtuvieron 144 observaciones.

## 2. Almacenamiento en HDFS

El archivo se guardó en la siguiente ruta:

`/user/ubuntu/evaluacion_recuperativa/datos/aeronaves.jsonl`

## 3. Uso de Hive

Se creó una tabla externa en Hive para consultar los datos almacenados en HDFS.

Los archivos utilizados fueron:

- `captura.py`: realiza las consultas a la API.
- `crear_tabla.hql`: crea la tabla en Hive.
- `indicadores.hql`: contiene las consultas de los indicadores.

## 4. Resultados

### Indicador 1: Cantidad de aeronaves por altitud

| Rango | Cantidad |
|---|---:|
| Ground | 0 |
| Baja | 59 |
| Media | 48 |
| Alta | 37 |
| Total | 144 |

### Indicador 2: Velocidad promedio por altitud

| Rango | Velocidad promedio |
|---|---:|
| Baja | 160,49 nudos |
| Media | 346,50 nudos |
| Alta | 429,98 nudos |

## 5. Conclusión

Con este trabajo pude obtener datos desde una API, almacenarlos en HDFS y trabajar con Hive para realizar las consultas. Finalmente, obtuve los resultados de los dos indicadores solicitados en la evaluación.
