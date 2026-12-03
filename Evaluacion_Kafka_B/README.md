# evaluacion kafka y spark

## de que trata el trabajo

en esta evaluacion se trabajo con datos de disponibilidad de bicicletas de bicing, en barcelona.

la idea fue obtener la informacion desde una api, enviarla a kafka y despues procesarla con spark para calcular algunos indicadores.

## herramientas utilizadas

- python
- apache kafka
- apache spark
- docker

## como funciona

1. primero se obtiene la informacion desde la api de citybikes.
2. despues python envia los datos a kafka.
3. cada estacion se envia como un mensaje independiente.
4. spark lee los mensajes y procesa la informacion.
5. finalmente se calculan los indicadores y se guardan en un archivo json.

## topico de kafka

nombre: bicing_abastecimiento_almendrakuyen-eng

particiones: 3

replicas: 1

## resultados

con los datos procesados se obtuvieron los siguientes resultados:

- total de estaciones: 547
- estaciones sin bicicletas: 64
- estaciones con bicicletas: 483
- porcentaje de estaciones sin bicicletas: 11,7 %

los resultados tambien se encuentran en la carpeta resultados, en el archivo indicadores.json.

## archivos del proyecto

- productor_citybikes.py: obtiene los datos de la api y los envia a kafka.
- procesamiento_spark.py: procesa los datos y calcula los indicadores.
- resultados/indicadores.json: contiene los resultados obtenidos.
- evidencias/: contiene las capturas del trabajo realizado.

## fuente de datos

https://api.citybik.es/gbfs/2/bicing/station_status.json
EOFcat > README.md <<'EOF'
# evaluacion kafka y spark

## de que trata el trabajo

en esta evaluacion se trabajo con datos de disponibilidad de bicicletas de bicing, en barcelona.

la idea fue obtener la informacion desde una api, enviarla a kafka y despues procesarla con spark para calcular algunos indicadores.

## herramientas utilizadas

- python
- apache kafka
- apache spark
- docker

## como funciona

1. primero se obtiene la informacion desde la api de citybikes.
2. despues python envia los datos a kafka.
3. cada estacion se envia como un mensaje independiente.
4. spark lee los mensajes y procesa la informacion.
5. finalmente se calculan los indicadores y se guardan en un archivo json.

## topico de kafka

nombre: bicing_abastecimiento_almendrakuyen-eng

particiones: 3

replicas: 1

## resultados

con los datos procesados se obtuvieron los siguientes resultados:

- total de estaciones: 547
- estaciones sin bicicletas: 64
- estaciones con bicicletas: 483
- porcentaje de estaciones sin bicicletas: 11,7 %

los resultados tambien se encuentran en la carpeta resultados, en el archivo indicadores.json.

## archivos del proyecto

- productor_citybikes.py: obtiene los datos de la api y los envia a kafka.
- procesamiento_spark.py: procesa los datos y calcula los indicadores.
- resultados/indicadores.json: contiene los resultados obtenidos.
- evidencias/: contiene las capturas del trabajo realizado.

## fuente de datos

https://api.citybik.es/gbfs/2/bicing/station_status.json
