from flask import Flask, jsonify
import requests

app = Flask(__name__)

API_TOKEN = "yWKjzGEOAuiBi7FrxV6fpKEtudqU6DwdGuj-x-iIN8A"  # your AVWX token

def get_metar(icao):
    url = f"https://avwx.rest/api/metar/{icao}"
    headers = {"Authorization": f"BEARER {API_TOKEN}"}
    response = requests.get(url, headers=headers)
    if response.status_code == 200:
        data = response.json()
        return {
            "icao": icao,
            "raw": data.get("raw", "N/A"),
            "wind": data.get("wind_direction", {}).get("repr", "VRB") + " at " +
                    str(data.get("wind_speed", {}).get("value", 0)) + "kt",
            "visibility": str(data.get("visibility", {}).get("value", "N/A")) + "m",
            "temperature": str(data.get("temperature", {}).get("value", "N/A")) + "°C",
            "altimeter": str(data.get("altimeter", {}).get("value", "N/A")) + "hPa"
        }
    else:
        return {"icao": icao, "error": response.text}

@app.route("/atis/<icaos>")
def atis(icaos):
    codes = icaos.split(",")
    reports = [get_metar(code.strip()) for code in codes]
    return jsonify(reports)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)