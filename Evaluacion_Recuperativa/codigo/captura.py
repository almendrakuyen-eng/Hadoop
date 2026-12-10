import urllib.request, json, time

url = "https://api.adsb.lol/v2/point/-33.393/-70.785/150"
archivo = "/home/ubuntu/Evaluacion_Recuperativa/datos/aeronaves.jsonl"
total = 0

with open(archivo, "w") as f:
    for i in range(30):
        try:
            req = urllib.request.Request(url, headers={"User-Agent":"BigData-INACAP"})
            with urllib.request.urlopen(req, timeout=20) as r:
                data = json.loads(r.read().decode())

            aviones = data.get("ac") or []
            for a in aviones:
                a["now"] = data.get("now")
                f.write(json.dumps(a) + "\n")
                total += 1

            f.flush()
            print(f"Consulta {i+1}/30 | Aeronaves: {len(aviones)} | Total: {total}")
        except Exception as e:
            print(f"Error consulta {i+1}: {e}")

        if i < 29:
            time.sleep(10)

print("CAPTURA FINALIZADA. Total:", total)
