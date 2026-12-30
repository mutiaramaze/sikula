import streamlit as st
from pathlib import Path

# Load CSS
st.set_page_config(page_title="Ringkasan Analisis - Sikula", layout="wide")
css_path = Path(__file__).parent.parent / "styles" / "ringkasan_analisis.css"
st.markdown(f"<style>{css_path.read_text(encoding='utf-8')}</style>", unsafe_allow_html=True)

# --- DATA DUMMY (nanti ganti dengan data hasil analisis AI / backend) ---
hasil = st.session_state.get(
    "hasil_analisis",
    {
        "ikon": "🥬",
        "kategori": "Organik",
        "deskripsi": "Sisa sayur dan kulit buah harian dari dapur.",
        "berat": "3,0 kg",
        "kondisi": "Kotor / basah",
        "jumlah_foto": "1 foto",
        "metode": "Kompos Ember Rumah Tangga",
        "deskripsi_metode": "Ubah sisa sayur dan kulit buah menjadi pupuk kompos padat hemat biaya untuk tanaman.",
        "tingkat_dan_waktu": "Mudah · ±30 menit",
        "alat": [
            "Ember bertutup",
            "Sekop kecil / kayu pengaduk",
            "Pisau cacah",
        ],
        "bahan": [
            "Daun kering atau sobekan kardus",
            "Tanah kebun secukupnya",
            "Air secukupnya",
        ],
        "potensi_ekonomi": "Rp 7.750 – Rp 14.750",
        "deskripsi_ekonomi": "Kompos matang bernilai jual kemasan sekaligus menghemat pembelian pupuk untuk kebun rumah.",
        "opsi_pemanfaatan": [
            {
                "judul": "Pakai Sendiri untuk Tanaman",
                "deskripsi": "Hemat beli pupuk kompos kemasan untuk pot & halaman.",
                "badge": "Hemat Rp 15rb/pack",
            },
            {
                "judul": "Jual Kemasan 1 kg",
                "deskripsi": "Tawarkan ke tetangga atau marketplace pecinta tanaman.",
                "badge": "Rp 8rb–15rb/kg",
            },
            {
                "judul": "Tukar Komunitas Kebun",
                "deskripsi": "Barternya bisa dengan bibit atau media tanam lokal.",
                "badge": "Ekonomi sirkular",
            },
        ],
    },
)

# --- HEADER ---
st.markdown(
    """
    <p class="ra-eyebrow">Detail Limbah</p>
    <p class="ra-title">Ringkasan Analisis KULA</p>
    """,
    unsafe_allow_html=True,
)

col_kiri, col_kanan = st.columns([2, 1], gap="large")

# --- KOLOM KIRI: KONTEN UTAMA ---
with col_kiri:
    # 1. Kartu Hero Kategori
    st.markdown(
        f"""
        <div class="ra-card">
            <div class="ra-hero">
                <div class="ra-hero-icon">{hasil["ikon"]}</div>
                <div>
                    <p class="ra-hero-title">{hasil["kategori"]}</p>
                    <p class="ra-hero-sub">{hasil["deskripsi"]}</p>
                    <div class="ra-meta-row">
                        <span class="ra-meta-pill">{hasil["berat"]}</span>
                        <span class="ra-meta-pill">{hasil["kondisi"]}</span>
                        <span class="ra-meta-pill">{hasil["jumlah_foto"]}</span>
                    </div>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # 2. Kartu Rekomendasi Pengolahan
    st.markdown(
        f"""
        <div class="ra-card">
            <p class="ra-section-label">Rekomendasi Pengolahan</p>
            <div class="ra-rekom-box">
                <div class="ra-rekom-icon">♻️</div>
                <div>
                    <p class="ra-rekom-title">{hasil["metode"]}</p>
                    <p class="ra-rekom-desc">{hasil["deskripsi_metode"]}</p>
                    <span class="ra-badge-soft">{hasil["tingkat_dan_waktu"]}</span>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # 3. Kartu Alat & Bahan (bersih tanpa ikon per item)
    alat_html = "".join(f'<span class="ra-chip">{a}</span>' for a in hasil["alat"])
    bahan_html = "".join(f'<span class="ra-chip">{b}</span>' for b in hasil["bahan"])
    st.markdown(
        f"""
        <div class="ra-card">
            <p class="ra-section-label">Persiapan</p>
            <p class="ra-sub-heading">Alat & Bahan yang Dibutuhkan</p>
            <p class="ra-group-label">Alat</p>
            <div class="ra-chip-wrap">{alat_html}</div>
            <p class="ra-group-label">Bahan</p>
            <div class="ra-chip-wrap">{bahan_html}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # 4. Kartu Potensi Nilai Ekonomi
    opsi_html = "".join(
        f"""
        <div class="ra-opsi-item">
            <div>
                <p class="ra-opsi-title">{o["judul"]}</p>
                <p class="ra-opsi-desc">{o["deskripsi"]}</p>
            </div>
            <span class="ra-opsi-pill">{o["badge"]}</span>
        </div>
        """
        for o in hasil["opsi_pemanfaatan"]
    )
    st.markdown(
        f"""
        <div class="ra-ekonomi-card">
            <div class="ra-ekonomi-top">
                <p class="ra-ekonomi-label">Potensi Nilai Ekonomi</p>
                <p class="ra-ekonomi-value">{hasil["potensi_ekonomi"]}</p>
                <p class="ra-ekonomi-desc">{hasil["deskripsi_ekonomi"]}</p>
            </div>
            <div class="ra-ekonomi-bottom">
                <p class="ra-sub-heading">Hasil Pengolahan Bisa Dijual atau Diapakan?</p>
                <div class="ra-opsi-grid">{opsi_html}</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

# --- KOLOM KANAN: RINGKASAN & AKSI ---
with col_kanan:
    st.markdown(
                f"""<div class="ra-card">
        <p class="ra-summary-title">✓ Ringkasan</p>
        <div class="ra-summary-item">
        <div class="ra-summary-icon">
        <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="3" width="7" height="7"/><rect x="14" y="3" width="7" height="7"/><rect x="14" y="14" width="7" height="7"/><rect x="3" y="14" width="7" height="7"/></svg>
        </div>
        <div>
        <p class="ra-summary-key">Kategori</p>
        <p class="ra-summary-val">{hasil["kategori"]}</p>
        </div>
        </div>
        <div class="ra-summary-item">
        <div class="ra-summary-icon">
        <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M6 2L3 6v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2V6l-3-4z"/><line x1="3" y1="6" x2="21" y2="6"/><path d="M16 10a4 4 0 0 1-8 0"/></svg>
        </div>
        <div>
        <p class="ra-summary-key">Berat</p>
        <p class="ra-summary-val">{hasil["berat"]}</p>
        </div>
        </div>
        <div class="ra-summary-item">
        <div class="ra-summary-icon">
        <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/></svg>
        </div>
        <div>
        <p class="ra-summary-key">Kondisi</p>
        <p class="ra-summary-val">{hasil["kondisi"]}</p>
        </div>
        </div>
        <div class="ra-summary-item">
        <div class="ra-summary-icon">
        <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M11 20A7 7 0 0 1 9.8 6.1C15.5 5 17 4.48 19 2c1 2 2 4.18 2 8 0 5.5-4.78 10-10 10Z"/><path d="M2 21c0-3 1.85-5.36 5.08-6C9.5 14.52 12 13 13 12"/></svg>
        </div>
        <div>
        <p class="ra-summary-key">Metode Pilihan</p>
        <p class="ra-summary-val">{hasil["metode"]}</p>
        </div>
        </div>
        <p class="ra-section-label" style="margin-top:14px;">Langkah Selanjutnya</p>
        <div class="ra-step-list">
        <div class="ra-step-item"><span class="ra-step-num">1</span> Setujui rekomendasi KULA</div>
        <div class="ra-step-item"><span class="ra-step-num">2</span> Lakukan pengolahan bertahap</div>
        <div class="ra-step-item"><span class="ra-step-num">3</span> Pantau progres & unggah bukti</div>
        </div>
        </div>""",
        unsafe_allow_html=True,
    )
    st.markdown('<div class="ra-btn-primary">', unsafe_allow_html=True)
    if st.button("Setujui & Lanjutkan →", use_container_width=True):
        # TODO: Simpan pilihan ke backend / PostgreSQL lalu arahkan ke detail pengolahan
        st.switch_page("pages/detail_pengolahan.py")
    st.markdown("</div>", unsafe_allow_html=True)

    st.markdown('<div class="ra-btn-secondary">', unsafe_allow_html=True)
    if st.button("Tidak Setuju · Cari Opsi Lain", use_container_width=True):
        st.toast("Memuat opsi pengolahan lain...")
        # TODO: Panggil backend untuk rekomendasi alternatif
    st.markdown("</div>", unsafe_allow_html=True)