CREATE EXTERNAL TABLE IF NOT EXISTS aeronaves (
    hex STRING,
    flight STRING,
    alt_baro STRING,
    gs DOUBLE,
    lat DOUBLE,
    lon DOUBLE,
    now BIGINT
)
ROW FORMAT SERDE 'org.apache.hive.hcatalog.data.JsonSerDe'
STORED AS TEXTFILE
LOCATION '/user/ubuntu/evaluacion_recuperativa/datos';
