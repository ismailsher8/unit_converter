import os
from flask import Flask, request, jsonify

app = Flask(__name__)

units = {
    "Meter": 1,
    "Centimeter": 0.01,
    "Kilometer": 1000,
    "Inch": 0.0254,
    "Foot": 0.3048,
    "Mile": 1609.344,
    "Pascal": 1,
    "Kilopascal": 1000,
    "Megapascal": 1e6,
    "Bar": 1e5,
    "PSI": 6894.76,
    "Atm": 101325,
    "Newton": 1,
    "Kilonewton": 1000,
    "Pound-force": 4.44822,
    "Kilogram-force": 9.80665,
    "Joule": 1,
    "Kilojoule": 1000,
    "Calorie": 4.184,
    "kWh": 3.6e6,
    "BTU": 1055.06,
    "Watt": 1,
    "Kilowatt": 1000,
    "Megawatt": 1e6,
    "Horsepower": 745.7,
    "Kilogram": 1,
    "Gram": 0.001,
    "Tonne": 1000,
    "Pound": 0.453592,
    "Ounce": 0.0283495,
    "Newton-meter": 1,
    "Kilonewton-meter": 1000,
    "Pound-foot": 1.35582,
    "Pound-inch": 0.112985,
}


@app.route("/")
def home():
    return open("index.html").read()


@app.route("/convert")
def convert():
    value = float(request.args.get("value"))
    from_unit = request.args.get("from_unit")
    to_unit = request.args.get("to_unit")
    in_base = value * units[from_unit]
    result = in_base / units[to_unit]
    return jsonify({"result": round(result, 6)})


app.run(debug=False, host="0.0.0.0", port=int(os.environ.get("PORT", 8080)))
