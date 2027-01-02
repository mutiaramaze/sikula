import io
import uuid
from pathlib import Path

import streamlit as st
from PIL import Image

from backend.database.connection import get_supabase

FOLDER_FOTO = Path(__file__).resolve().parents[2] / "uploads"


def simpan_foto(isi_foto):
    FOLDER_FOTO.mkdir(exist_ok=True)
    gambar = Image.open(io.BytesIO(isi_foto)).convert("RGB")
    gambar.thumbnail((1280, 1280))
    nama = f"{uuid.uuid4().hex}.jpg"
    gambar.save(FOLDER_FOTO / nama, "JPEG")
    return f"uploads/{nama}"


def simpan_limbah(data):
    """Simpan data_limbah dari halaman input. Hasilnya adalah id limbah."""
    auth = st.session_state["auth"]
    supabase = get_supabase()
    sesi = supabase.auth.set_session(auth["access_token"], auth["refresh_token"]).session
    auth["access_token"] = sesi.access_token
    auth["refresh_token"] = sesi.refresh_token

    kategori = (supabase.table("waste_categories").select("id")
                .eq("name", data["kategori"]).single().execute())
    alamat = [simpan_foto(f["bytes"]) for f in data["foto"][:4]]

    hasil = supabase.table("wastes").insert({
        "user_id": auth["user_id"],
        "category_id": kategori.data["id"],
        "image_url": alamat[0] if alamat else None,
        "description": data["deskripsi"].strip(),
        "weight_kg": data["berat"],
        "condition": data["kondisi"].lower(),
    }).execute()
    waste_id = hasil.data[0]["id"]

    if alamat:
        supabase.table("waste_images").insert(
            [{"waste_id": waste_id, "image_url": url} for url in alamat]
        ).execute()
    return waste_id