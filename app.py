from flask import Flask, request, jsonify, render_template
from flask_sqlalchemy import SQLAlchemy
from models import Buku, Majalah, hitung_per_tahun

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///perpus.db"
db = SQLAlchemy(app)


# ---------- Tabel database ----------
class ItemDB(db.Model):
    __tablename__ = "items"
    id = db.Column(db.Integer, primary_key=True)
    jenis = db.Column(db.String(20), nullable=False)     # buku / majalah
    judul = db.Column(db.String(200), nullable=False)
    tahun = db.Column(db.Integer, nullable=False)
    extra = db.Column(db.String(100), nullable=False)    # penulis / edisi

    def to_object(self):
        """Mengubah baris database menjadi objek OOP."""
        if self.jenis == "buku":
            return Buku(self.judul, self.tahun, self.extra)
        return Majalah(self.judul, self.tahun, self.extra)

    def to_dict(self):
        """Mengubah data menjadi format yang bisa dikirim sebagai JSON."""
        return {
            "id": self.id,
            "jenis": self.jenis,
            "judul": self.judul,
            "tahun": self.tahun,
            "extra": self.extra,
            "deskripsi": self.to_object().deskripsi(),
        }


with app.app_context():
    db.create_all()          # membuat tabel kalau belum ada


# ---------- Halaman website ----------
@app.route("/")
def home():
    return render_template("index.html")


# ---------- API ----------
@app.route("/api/items", methods=["GET"])
def list_items():
    try:
        items = ItemDB.query.order_by(ItemDB.id).all()
        return jsonify([i.to_dict() for i in items]), 200
    except Exception as e:
        return jsonify({"error": "Kesalahan server", "detail": str(e)}), 500


@app.route("/api/items/<int:item_id>", methods=["GET"])
def get_item(item_id):
    try:
        item = db.session.get(ItemDB, item_id)
        if item is None:
            return jsonify({"error": f"Item id {item_id} tidak ditemukan"}), 404
        return jsonify(item.to_dict()), 200
    except Exception as e:
        return jsonify({"error": "Kesalahan server", "detail": str(e)}), 500


@app.route("/api/items", methods=["POST"])
def add_item():
    try:
        data = request.get_json(silent=True)
        if not data:
            return jsonify({"error": "Body JSON kosong atau tidak valid"}), 400

        jenis = str(data.get("jenis", "")).strip().lower()
        judul = str(data.get("judul", "")).strip()
        extra = str(data.get("extra", "")).strip()
        tahun = data.get("tahun")

        if jenis not in ("buku", "majalah"):
            return jsonify({"error": "Jenis harus 'buku' atau 'majalah'"}), 400
        if not judul or not extra:
            return jsonify({"error": "Judul dan penulis/edisi tidak boleh kosong"}), 400
        if not isinstance(tahun, int):
            return jsonify({"error": "Tahun harus berupa angka"}), 400

        item = ItemDB(jenis=jenis, judul=judul, tahun=tahun, extra=extra)
        db.session.add(item)
        db.session.commit()
        return jsonify(item.to_dict()), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({"error": "Kesalahan server", "detail": str(e)}), 500


@app.route("/api/items/<int:item_id>", methods=["DELETE"])
def delete_item(item_id):
    try:
        item = db.session.get(ItemDB, item_id)
        if item is None:
            return jsonify({"error": f"Item id {item_id} tidak ditemukan"}), 404
        db.session.delete(item)
        db.session.commit()
        return jsonify({"pesan": "Berhasil dihapus"}), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({"error": "Kesalahan server", "detail": str(e)}), 500


@app.route("/api/statistik", methods=["GET"])
def statistik():
    try:
        items = ItemDB.query.all()
        objek = [i.to_object() for i in items]
        return jsonify(hitung_per_tahun(objek)), 200
    except Exception as e:
        return jsonify({"error": "Kesalahan server", "detail": str(e)}), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
