
"""
Tugas 12 - Aplikasi Flask sederhana untuk dideploy ke platform PaaS.
"""

import os
import datetime
from flask import Flask, jsonify

app = Flask(__name__)

NAMA_KELOMPOK = "ZZEYF FAMS"


@app.route("/")
def index():
    waktu_server = datetime.datetime.now()

    return f"""
    <html>
        <head>
            <title>FoodGo - Tugas 12</title>
        </head>
        <body>
            <h1>FoodGo - Implementasi PaaS</h1>
            <h2>Kelompok: {NAMA_KELOMPOK}</h2>
            <p>Waktu Server: {waktu_server}</p>
            <p>Status aplikasi: Berjalan</p>
            <a href="/health">Cek Health API</a>
        </body>
    </html>
    """


@app.route("/health")
def health():
    waktu_server = datetime.datetime.now().isoformat()

    return jsonify({
        "status": "ok",
        "timestamp": waktu_server
    })


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
