from flask_cors import CORS
from flask import Flask, request, jsonify

app = Flask(__name__)
CORS(app)

# Data training dari tabel
data = [
    {"baterai": "Kuat", "kamera": "Tinggi", "harga": "Sangat murah", "layak": "Ya"},
    {"baterai": "Kuat", "kamera": "Tinggi", "harga": "Sangat mahal", "layak": "Ya"},
    {"baterai": "Kuat", "kamera": "Sedang", "harga": "Mahal", "layak": "Ya"},
    {"baterai": "Kuat", "kamera": "Rendah", "harga": "Mahal", "layak": "Tidak"},
    {"baterai": "Cukup", "kamera": "Tinggi", "harga": "Sangat murah", "layak": "Ya"},
    {"baterai": "Cukup", "kamera": "Sedang", "harga": "Mahal", "layak": "Ya"},
    {"baterai": "Cukup", "kamera": "Sedang", "harga": "Sangat mahal", "layak": "Ya"},
    {"baterai": "Cukup", "kamera": "Tinggi", "harga": "Murah", "layak": "Ya"},
    {"baterai": "Cukup", "kamera": "Rendah", "harga": "Mahal", "layak": "Tidak"},
    {"baterai": "Lemah", "kamera": "Tinggi", "harga": "Sangat murah", "layak": "Ya"},
    {"baterai": "Lemah", "kamera": "Sedang", "harga": "Mahal", "layak": "Tidak"},
    {"baterai": "Lemah", "kamera": "Sedang", "harga": "Murah", "layak": "Tidak"},
    {"baterai": "Lemah", "kamera": "Rendah", "harga": "Sangat mahal", "layak": "Tidak"},
    {"baterai": "Lemah", "kamera": "Rendah", "harga": "Sangat murah", "layak": "Tidak"}
]

def hitung_naive_bayes(kondisi, label):
    total = len(data)
    total_label = len([d for d in data if d["layak"] == label])
    p_label = total_label / total

    p_baterai = len([d for d in data if d["layak"] == label and d["baterai"] == kondisi["baterai"]]) / total_label
    p_kamera = len([d for d in data if d["layak"] == label and d["kamera"] == kondisi["kamera"]]) / total_label
    p_harga = len([d for d in data if d["layak"] == label and d["harga"] == kondisi["harga"]]) / total_label

    return p_label * p_baterai * p_kamera * p_harga


@app.route("/predict", methods=["POST"])
def predict():
    kondisi = request.get_json()
    pYa = hitung_naive_bayes(kondisi, "Ya")
    pTidak = hitung_naive_bayes(kondisi, "Tidak")

    hasil = "Layak Direkomendasikan ✅" if pYa > pTidak else "Tidak Layak ❌"

    return jsonify({
        "pYa": round(pYa, 6),
        "pTidak": round(pTidak, 6),
        "hasil": hasil
    })


if __name__ == "__main__":
    app.run(debug=True)