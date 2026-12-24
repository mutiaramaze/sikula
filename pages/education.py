import streamlit as st
from pathlib import Path

css = (Path(__file__).parent.parent / "styles" / "education.css").read_text(encoding="utf-8")
st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)

st.markdown("""<p class="kecil">Jelajahi Sikula</p><p class="judul">Edukasi</p>
<p class="sub">Belajar, praktikkan, bagikan.</p>
<p class="slogan">Pengetahuan untuk bumi yang lebih baik.</p>""", unsafe_allow_html=True)

KELAS = [
    ("♻️", "#e5f0dd", 6, "Dasar Pemilahan", "Kenali 5 kategori limbah dari rumah"),
    ("🌱", "#fff0d9", 8, "Kompos Tanpa Bau", "Ubah sisa dapur menjadi nutrisi tanah"),
    ("🗑️", "#e8effd", 5, "Hidup Minim Sampah", "Kebiasaan sederhana yang berdampak besar"),
]

kolom = st.columns(3, gap="medium")
for i, (ikon, warna, menit, nama, ket) in enumerate(KELAS):
    with kolom[i]:
        with st.container(key=f"kelas_{i}"):
            st.markdown(
                f'<div class="atas" style="background:{warna}"><div class="bulat">{ikon}</div></div>'
                f'<div class="isi"><p class="kecil">Kelas singkat • {menit} menit</p>'
                f'<p class="nama">{nama}</p><p class="ket">{ket}</p></div>',
                unsafe_allow_html=True,
            )
            if st.button("Mulai belajar →", key=f"mulai_{i}", width="stretch"):
                st.toast("Materi kelas belum tersedia.")