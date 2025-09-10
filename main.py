from flask import Flask, jsonify
import requests
import os

app = Flask(__name__)

API_KEY = os.getenv("AVWX_API_KEY")  # put your AVWX API key in Railway later

def get_metar(icao):
    url = f"https://avwx.rest/api/metar/{icao}"
    headers = {"Authorization": f"Bearer {API_KEY}"}
    response = requests.get(url, headers=headers)
    if response.status_code == 200:
        data = response.json()
        return {
            "icao": icao,
            "raw": data.get("raw", ""),
            "wind": data.get("wind_direction", {}).get("value"),
            "visibility": data.get("visibility", {}).get("repr"),
            "temperature": data.get("temperature", {}).get("value"),
            "altimeter": data.get("altimeter", {}).get("value")
        }
    return {"icao": icao, "error": "Could not fetch METAR"}

@app.route("/atis/<icao>")
def atis(icao):
    return jsonify(get_metar(icao))

@app.route("/atis_multi/<icaos>")
def atis_multi(icaos):
    codes = icaos.split(",")
    return jsonify([get_metar(code.strip()) for code in codes])

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)