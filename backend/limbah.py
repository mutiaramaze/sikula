import io
import uuid
from pathlib import Path

from PIL import Image

from backend.db import get_conn

FOLDER_FOTO = Path(__file__).parent.parent / "uploads"


def simpan_foto(foto):
    """Simpan satu foto ke folder uploads dan kembalikan alamat filenya."""
    FOLDER_FOTO.mkdir(exist_ok=True)
    gambar = Image.open(io.BytesIO(foto.getvalue())).convert("RGB")
    gambar.thumbnail((1280, 1280))
    nama = f"{uuid.uuid4().hex}.jpg"
    gambar.save(FOLDER_FOTO / nama, "JPEG")
    return f"uploads/{nama}"


def simpan_limbah(user_id, kategori, deskripsi, berat, kondisi, daftar_foto):
    """Simpan data limbah beserta fotonya. Hasilnya adalah id limbah."""
    alamat = [simpan_foto(f) for f in daftar_foto[:4]]
    with get_conn() as conn:
        baris = conn.execute(
            """INSERT INTO wastes
               (user_id, category_id, image_url, description, weight_kg, condition)
               VALUES (%s, (SELECT id FROM waste_categories WHERE name = %s),
                       %s, %s, %s, %s)
               RETURNING id""",
            (user_id, kategori, alamat[0] if alamat else None,
             deskripsi.strip(), berat, kondisi.lower()),
        ).fetchone()
        for url in alamat:
            conn.execute(
                "INSERT INTO waste_images (waste_id, image_url) VALUES (%s, %s)",
                (baris["id"], url),
            )
    return baris["id"]