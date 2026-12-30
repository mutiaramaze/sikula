import streamlit as st
import html
import time

with open("styles/analysis.css", encoding="utf-8") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

data = st.session_state.get("data_limbah")
if not data:
    st.switch_page("pages/input_limbah.py")

kategori = html.escape(str(data.get("kategori", "Lainnya")))
kondisi = html.escape(str(data.get("kondisi", "-")))
jumlah_foto = int(data.get("jumlah_foto", 0))
berat_val = float(data.get("berat", 0.0) or 0.0)
berat_teks = f"{berat_val:.1f} kg" if berat_val > 0 else "Berat belum diisi"

LANGKAH = [
    ("Membaca foto & deskripsi", f"Memeriksa {jumlah_foto} foto dan catatan kondisimu"),
    ("Mengenali jenis limbah", f"Mencocokkan kategori {kategori} ({kondisi})"),
    ("Mencari metode terbaik", "Memilih cara pengolahan yang paling aman & tepat"),
    ("Menyusun ringkasan KULA", "Menyiapkan panduan praktis untuk halaman hasil"),
]
PROGRESS = [22, 48, 76, 94]


def render_kartu(aktif: int, persen: int, selesai: bool = False) -> str:
    baris_langkah = []
    for idx, (judul, detail) in enumerate(LANGKAH):
        if idx < aktif:
            state, ikon = "done", "&#10003;"
        elif idx == aktif:
            state, ikon = "active", '<span class="kula-dot"></span>'
        else:
            state, ikon = "pending", str(idx + 1)

        baris_langkah.append(
            f'<div class="kula-step {state}">'
            f'<div class="kula-step-icon">{ikon}</div>'
            f'<div><div class="kula-step-title">{judul}</div>'
            f'<div class="kula-step-desc">{detail}</div></div>'
            f"</div>"
        )

    badge = "ANALISIS SELESAI" if selesai else "ASISTEN AI · KULA"
    judul_utama = (
        "Ringkasan pengolahan siap!"
        if selesai
        else "KULA sedang menganalisis limbahmu..."
    )
    subjudul = (
        "Analisis selesai. Lanjutkan untuk melihat panduan pengolahan lengkap."
        if selesai
        else "Tunggu sebentar, AI sedang mencocokkan jenis, berat, dan kondisi limbahmu."
    )
    orb_class = "kula-orb done" if selesai else "kula-orb"

    return (
        '<div class="kula-wrap">'
        '<div class="kula-box">'
        f'<div class="{orb_class}">'
        '<span class="kula-ring"></span>'
        '<img src="/app/static/images/kula.svg" class="kula-logo" alt="KULA">'
        "</div>"
        f'<div class="kula-badge">{badge}</div>'
        f'<h2 class="kula-heading">{judul_utama}</h2>'
        f'<p class="kula-sub">{subjudul}</p>'
        '<div class="kula-chips">'
        f"<span>{kategori}</span>"
        f"<span>{berat_teks}</span>"
        f"<span>{kondisi}</span>"
        f"<span>{jumlah_foto} foto</span>"
        "</div>"
        '<div class="kula-progress-head">'
        f"<span>Progres analisis</span><span>{persen}%</span>"
        "</div>"
        '<div class="kula-progress-track">'
        f'<div class="kula-progress-fill" style="width: {persen}%;"></div>'
        "</div>"
        f'<div class="kula-steps">{"".join(baris_langkah)}</div>'
        "</div>"
        "</div>"
    )


placeholder = st.empty()

if not st.session_state.get("analisis_selesai", False):
    for i in range(len(LANGKAH)):
        placeholder.markdown(render_kartu(i, PROGRESS[i]), unsafe_allow_html=True)
        # panggil model ai disini
        time.sleep(0.9)

    st.session_state["analisis_selesai"] = True
    placeholder.markdown(
        render_kartu(len(LANGKAH), 100, selesai=True),
        unsafe_allow_html=True,
    )
    time.sleep(0.5)

    st.switch_page("pages/ringkasan_analisis.py")
else:
    placeholder.markdown(
        render_kartu(len(LANGKAH), 100, selesai=True),
        unsafe_allow_html=True,
    )

_, tengah, _ = st.columns([1.2, 1.6, 1.2])
with tengah:
    col_a, col_b = st.columns(2, gap="small")
    with col_a:
        if st.button("Ulangi simulasi", use_container_width=True):
            st.session_state["analisis_selesai"] = False
            st.rerun()
    with col_b:
        if st.button("Kembali", type="primary", use_container_width=True):
            st.switch_page("pages/input_limbah.py")