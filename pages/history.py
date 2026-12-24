import streamlit as st

with open("styles/history.css", encoding="utf-8") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# --- DATA DUMMY (nanti ganti dengan query PostgreSQL) ---
data_berjalan = [
    {
        "id": 1,
        "judul": "Pot dari botol plastik",
        "selesai": 4,
        "total": 8,
    }
]

data_selesai = [
    {"judul": "Ecobrick", "jenis": "Bungkus plastik", "berat": "500 gram", "tanggal": "10 Desember 2026"},
    {"judul": "Ecobrick", "jenis": "Bungkus plastik", "berat": "500 gram", "tanggal": "10 Desember 2026"},
]

total_berjalan = len(data_berjalan)
total_selesai = len(data_selesai)
total_berat_kg = 12.8

# --- 1. HEADER ---
st.markdown("""
    <div class="riwayat-header">
        <div class="riwayat-eyebrow">JELAJAHI SIKULA</div>
        <div class="riwayat-title">Riwayat</div>
    </div>
""", unsafe_allow_html=True)

# --- 2. KARTU STATISTIK (3 KOLOM) ---
col1, col2, col3 = st.columns(3, gap="medium")

with col1:
    st.markdown(f"""
        <div class="stat-card">
            <div class="stat-value">{total_berjalan}</div>
            <div class="stat-label">Sedang dikerjakan</div>
        </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
        <div class="stat-card">
            <div class="stat-value">{total_selesai}</div>
            <div class="stat-label">Sudah selesai</div>
        </div>
    """, unsafe_allow_html=True)

with col3:
    berat_str = f"{total_berat_kg:.1f}".replace(".", ",")
    st.markdown(f"""
        <div class="stat-card">
            <div class="stat-value">{berat_str} kg</div>
            <div class="stat-label">Total limbah diolah</div>
        </div>
    """, unsafe_allow_html=True)

# --- 3. SECTION: SEDANG DIKERJAKAN ---
st.markdown('<div class="riwayat-section-title">Sedang dikerjakan</div>', unsafe_allow_html=True)

if not data_berjalan:
    st.markdown('<div class="riwayat-empty">BELUM ADA PENGOLAHAN YANG SEDANG BERJALAN</div>', unsafe_allow_html=True)
else:
    for item in data_berjalan:
        persen = int((item["selesai"] / item["total"]) * 100)
        with st.container(border=True):
            st.markdown('<span class="active-progress-marker"></span>', unsafe_allow_html=True)
            col_info, col_aksi = st.columns([3.5, 1.1], vertical_alignment="center")
            with col_info:
                st.markdown(f"""
                    <div class="active-title">{item["judul"]}</div>
                    <div class="active-subtitle">{item["selesai"]} dari {item["total"]} langkah selesai</div>
                    <div class="progress-track">
                        <div class="progress-fill" style="width: {persen}%;"></div>
                    </div>
                """, unsafe_allow_html=True)
            with col_aksi:
                if st.button("Lihat pengolahanmu", key=f"btn_lihat_{item['id']}", use_container_width=True):
                    st.switch_page("pages/detail_pengolahan.py")

# --- 4. SECTION: SUDAH SELESAI ---
st.markdown('<div class="riwayat-section-title" style="margin-top: 26px;">Sudah selesai</div>', unsafe_allow_html=True)

if not data_selesai:
    st.markdown('<div class="riwayat-empty">BELUM ADA PENGOLAHAN YANG KAMU LAKUKAN</div>', unsafe_allow_html=True)
else:
    cols = st.columns(2, gap="large")
    for idx, item in enumerate(data_selesai):
        with cols[idx % 2]:
            st.markdown(f"""
                <div class="done-card">
                    <div class="done-title">{item["judul"]}</div>
                    <div class="done-meta">{item["jenis"]}, {item["berat"]}, {item["tanggal"]}</div>
                </div>
            """, unsafe_allow_html=True)