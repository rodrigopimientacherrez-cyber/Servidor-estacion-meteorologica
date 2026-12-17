import os
import requests
from flask import Flask, jsonify
 
app = Flask(__name__)
 
# Código de nuestra estación meteorológica
STATION_ID = "IOLIVA129"
 
# Dirección de la API de Weather.com
URL_API = "https://api.weather.com/v2/pws/observations/current"
 
 
@app.route("/")
def inicio():
    return "Servidor meteorológico en funcionamiento."
@app.route("/api/estado")
def estado():
    # La clave se guarda como variable privada en Render
    api_key = os.environ.get("WEATHER_API_KEY")
 
    if not api_key:
        return jsonify({"error": "Falta configurar la clave API"}), 500
 
    try:
        respuesta = requests.get(
            URL_API,
            params={
                "stationId": STATION_ID,
                "format": "json",
                "units": "m",
                "apiKey": api_key
            },
            timeout=15
        )
        respuesta.raise_for_status()
        datos = respuesta.json()
 
        observaciones = datos.get("observations", [])
        if not observaciones:
            return jsonify({"error": "No hay datos de la estación"}), 502
 
        obs = observaciones[0]
        metric = obs.get("metric", {})
 
        resultado = {
            "estacion": STATION_ID,
            "fecha": obs.get("obsTimeLocal"),
            "temperatura_C": metric.get("temp"),
            "humedad_pct": obs.get("humidity"),
            "viento_kmh": metric.get("windSpeed"),
            "lluvia_acumulada_mm": metric.get("precipTotal")
        }
 
        return jsonify(resultado)
 
    except requests.RequestException:
        return jsonify({"error": "No se han podido consultar los datos"}), 502
 
 
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
