import json
from flask import Flask, jsonify

app = Flask(__name__)

# Data awal (Studi Kasus)
json_data_siswa = """
[
    {
        "nis"   : "2024001",
        "nama"  : "Andi Pratama",
        "kelas" : "XII-A",
        "nilai" : {
            "matematika"  : 88,
            "fisika"      : 75,
            "pemrograman" : 95,
            "bahasa_indonesia": 80
        }
    },
    {
        "nis"   : "2024002",
        "nama"  : "Bella Safira",
        "kelas" : "XII-A",
        "nilai" : {
            "matematika"  : 92,
            "fisika"      : 85,
            "pemrograman" : 90,
            "bahasa_indonesia": 88
        }
    },
    {
        "nis"   : "2024003",
        "nama"  : "Candra Wijaya",
        "kelas" : "XII-B",
        "nilai" : {
            "matematika"  : 70,
            "fisika"      : 68,
            "pemrograman" : 85,
            "bahasa_indonesia": 75
        }
    }
]
"""
# Data Akhir

@app.route('/baca-hasil', methods=['GET'])
def baca_hasil():
    try:
        with open("hasil_nilai_siswa.json", "r") as f:
            data = json.load(f)
        return jsonify(data)
    except FileNotFoundError:
        return jsonify({"pesan": "File belum ada, silakan akses /rekap dulu"}), 404
    
@app.route('/struktur', methods=['GET'])
def struktur_json():
    contoh_data = {
        "tipe_string": "Halo Gunadarma",
        "tipe_integer": 2026,
        "tipe_float": 3.75,
        "tipe_boolean_python": True,
        "tipe_null_python": None,
        "tipe_array": [1, 2, 3]
    }
    return jsonify(contoh_data)

@app.route('/rekap', methods=['GET'])
def rekap_nilai():
    # 1. Gunakan json.loads() untuk membaca data string
    daftar_siswa = json.loads(json_data_siswa)

    # 2. Logika perhitungan
    for siswa in daftar_siswa:
        nilai_list = list(siswa["nilai"].values())
        rata_rata  = sum(nilai_list) / len(nilai_list)
        status     = "LULUS" if rata_rata >= 75 else "REMEDIAL"
        
        # Menghitung rata-rata
        siswa["rata_rata"] = round(rata_rata, 2)
        siswa["status"]    = status

    # 3. Gunakan json.dump() untuk simpan ke file fisik
    nama_output = "hasil_nilai_siswa.json"
    with open(nama_output, "w", encoding="utf-8") as f:
        json.dump(daftar_siswa, f, indent=4, ensure_ascii=False)

    # 4. Gunakan jsonify() untuk kirim ke Thunder Client
    # (Ini secara otomatis menjalankan prinsip json.dumps)
    return jsonify({
        "keterangan": "Berhasil memproses data siswa",
        "file_tersimpan": nama_output,
        "results": daftar_siswa
    })

if __name__ == '__main__':
    # Jalankan server
    app.run(debug=True)