import requests
import json
import time
from kafka import KafkaProducer

URL = "https://api.citybik.es/gbfs/2/bicing/station_status.json"
TOPIC = "bicing_abastecimiento_almendrakuyen-eng"

producer = KafkaProducer(
    bootstrap_servers="localhost:9092",
    key_serializer=lambda k: k.encode("utf-8"),
    value_serializer=lambda v: json.dumps(v).encode("utf-8")
)

try:
    while True:
        r = requests.get(URL, timeout=20)
        r.raise_for_status()
        estaciones = r.json()["data"]["stations"]

        for e in estaciones:
            datos = {
                "station_id": e["station_id"],
                "num_bikes_available": e["num_bikes_available"],
                "num_docks_available": e["num_docks_available"],
                "last_reported": e["last_reported"]
            }
            resultado = producer.send(
                TOPIC, key=datos["station_id"], value=datos
            ).get(timeout=15)

            print("Enviado:", datos["station_id"],
                  "Particion:", resultado.partition,
                  "Offset:", resultado.offset)

        producer.flush()
        print("TOTAL PUBLICADO:", len(estaciones), flush=True)
        time.sleep(30)

except KeyboardInterrupt:
    print("Productor detenido.")
finally:
    producer.flush()
    producer.close()
