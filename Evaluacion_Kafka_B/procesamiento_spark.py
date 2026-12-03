from pyspark.sql import SparkSession
from pyspark.sql.functions import *
from pyspark.sql.types import *
from pyspark.sql.window import Window

spark = SparkSession.builder.appName("IndicadoresBicing").getOrCreate()

schema = StructType([
    StructField("station_id", StringType()),
    StructField("num_bikes_available", IntegerType()),
    StructField("num_docks_available", IntegerType()),
    StructField("last_reported", LongType())
])

df = spark.read.format("kafka") \
    .option("kafka.bootstrap.servers", "kafka:29092") \
    .option("subscribe", "bicing_abastecimiento_almendrakuyen-eng") \
    .option("startingOffsets", "earliest") \
    .option("endingOffsets", "latest").load()

df = df.select(from_json(col("value").cast("string"), schema).alias("d")).select("d.*").filter(col("station_id").isNotNull())

w = Window.partitionBy("station_id").orderBy(col("last_reported").desc())
df = df.withColumn("rn", row_number().over(w)).filter(col("rn") == 1)

resultado = df.agg(
    count("*").alias("total_estaciones"),
    sum(when(col("num_bikes_available") == 0, 1).otherwise(0)).alias("estaciones_sin_bicicletas"),
    sum(when(col("num_bikes_available") > 0, 1).otherwise(0)).alias("estaciones_con_bicicletas")
)

resultado = resultado.withColumn(
    "porcentaje_estaciones_sin_bicicletas",
    round(col("estaciones_sin_bicicletas") * 100 / col("total_estaciones"), 2)
).withColumn("fecha_calculo", current_timestamp())

resultado.coalesce(1).write.mode("overwrite").json("/tmp/indicadores_salida")
spark.stop()
PYcat > procesamiento_spark.py <<'PY'
from pyspark.sql import SparkSession
from pyspark.sql.functions import *
from pyspark.sql.types import *
from pyspark.sql.window import Window

spark = SparkSession.builder.appName("IndicadoresBicing").getOrCreate()

schema = StructType([
    StructField("station_id", StringType()),
    StructField("num_bikes_available", IntegerType()),
    StructField("num_docks_available", IntegerType()),
    StructField("last_reported", LongType())
])

df = spark.read.format("kafka") \
    .option("kafka.bootstrap.servers", "kafka:29092") \
    .option("subscribe", "bicing_abastecimiento_almendrakuyen-eng") \
    .option("startingOffsets", "earliest") \
    .option("endingOffsets", "latest").load()

df = df.select(from_json(col("value").cast("string"), schema).alias("d")).select("d.*").filter(col("station_id").isNotNull())

w = Window.partitionBy("station_id").orderBy(col("last_reported").desc())
df = df.withColumn("rn", row_number().over(w)).filter(col("rn") == 1)

resultado = df.agg(
    count("*").alias("total_estaciones"),
    sum(when(col("num_bikes_available") == 0, 1).otherwise(0)).alias("estaciones_sin_bicicletas"),
    sum(when(col("num_bikes_available") > 0, 1).otherwise(0)).alias("estaciones_con_bicicletas")
)

resultado = resultado.withColumn(
    "porcentaje_estaciones_sin_bicicletas",
    round(col("estaciones_sin_bicicletas") * 100 / col("total_estaciones"), 2)
).withColumn("fecha_calculo", current_timestamp())

resultado.coalesce(1).write.mode("overwrite").json("/tmp/indicadores_salida")
spark.stop()
