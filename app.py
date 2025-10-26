from flask import Flask, jsonify
from flask_cors import CORS
import time

print("⚙️ Flask ishga tushmoqda... kuting...")

# Flask ilovasini yaratamiz
app = Flask(__name__)
CORS(app)  # Frontend (React) bilan bog‘lanish uchun CORS yoqiladi

# Asosiy route
@app.route('/')
def home():
    return jsonify({
        "message": "✅ Flask backend ishlayapti!",
        "status": "success"
    })

# Tavsiyalar uchun API
@app.route("/api/recommendations", methods=["GET"])
def recommendations():
    return jsonify([
        {"name": "Toshkent", "desc": "Zamonaviy va tarixiy joylar uyg‘unligi."},
        {"name": "Samarqand", "desc": "Registon, Go‘ri Amir va qadimiy me’moriy yodgorliklar."},
        {"name": "Buxoro", "desc": "Ark qal’asi va Minorai Kalon bilan mashhur."}
    ])

# Serverni ishga tushirish
if __name__ == "__main__":
    print("🚀 Flask server ishga tushdi! http://127.0.0.1:5000 da oching.")
    time.sleep(1)
    app.run(host="127.0.0.1", port=5000, debug=True)
