import streamlit as st

with open("styles/detail_pengolahan.css", encoding="utf-8") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# --- DATA DUMMY LANGKAH (nanti ganti dengan data dari AI / PostgreSQL) ---
langkah_list = [
    {
        "no": 1,
        "judul": "Siapkan alat dan bahan",
        "deskripsi": "Siapkan 1 botol plastik 1,5 liter, cutter atau gunting, paku, kain flanel sepanjang 20 cm, tanah, dan bibit seperti kangkung atau selada.",
    },
    {
        "no": 2,
        "judul": "Cuci dan keringkan botol",
        "deskripsi": "Lepas label, bilas bagian dalam sampai tidak lengket, lalu keringkan agar pot tidak berbau atau berjamur.",
    },
    {
        "no": 3,
        "judul": "Tandai garis potong",
        "deskripsi": "Buat garis melingkar di tengah botol dengan spidol. Bagian atas akan jadi wadah tanam, bagian bawah jadi wadah air.",
    },
    {
        "no": 4,
        "judul": "Potong botol jadi dua",
        "deskripsi": "Potong pelan mengikuti garis, menjauhi arah tangan. Rapikan tepi yang tajam. Anak-anak perlu didampingi orang dewasa.",
    },
    {
        "no": 5,
        "judul": "Lubangi tutup botol",
        "deskripsi": "Letakkan tutup di atas alas kayu, lalu buat lubang di tengahnya dengan paku yang dipanaskan. Pegang paku dengan tang dan buka jendela. Pastikan didampingi orang dewasa.",
    },
    {
        "no": 6,
        "judul": "Pasang sumbu kain",
        "deskripsi": "Masukkan kain flanel lewat lubang tutup dan buat simpul agar tidak lepas. Sisakan ujung panjang di kedua sisi.",
    },
    {
        "no": 7,
        "judul": "Rakit pot dan wadah air",
        "deskripsi": "Isi bagian bawah dengan air. Balik bagian atas dan masukkan ke dalamnya sampai ujung sumbu terendam.",
    },
    {
        "no": 8,
        "judul": "Isi tanah dan tanam",
        "deskripsi": "Isi bagian atas dengan tanah di sekitar sumbu, tanam bibit, siram sedikit, lalu taruh di tempat yang terkena matahari.",
    },
]

# State progres (default: 4 dari 8 langkah selesai -> langkah ke-5 aktif)
if "jumlah_selesai" not in st.session_state:
    st.session_state.jumlah_selesai = 4

total_langkah = len(langkah_list)
selesai = st.session_state.jumlah_selesai
persen = int((selesai / total_langkah) * 100)

# --- 1. HEADER & PROGRESS BAR ---
st.markdown(f"""
    <div class="detail-title">Membuat pot dari botol plastik</div>
    <div class="detail-subtitle">{selesai} dari {total_langkah} langkah selesai</div>
    <div class="detail-progress-track">
        <div class="detail-progress-fill" style="width: {persen}%;"></div>
    </div>
    <div class="detail-desc">
        Kamu akan membuat sistem penyiraman tanaman otomatis menggunakan botol bekas dan sumbu kain.
        Cara ini memungkinkan air terserap secara bertahap dari bagian bawah wadah menuju media tanam,
        sehingga kelembapan tanah tetap terjaga dan frekuensi penyiraman manual dapat dikurangi.
    </div>
    <div class="detail-estimate">Estimasi waktu pengerjaan: 30 menit.</div>
""", unsafe_allow_html=True)

# --- 2. GRID 2 KOLOM KARTU LANGKAH + TOMBOL SELESAI ---
col_grid, col_aksi = st.columns([4.2, 1], vertical_alignment="bottom", gap="large")

with col_grid:
    cols = st.columns(2, gap="medium")
    for idx, step in enumerate(langkah_list):
        no = step["no"]
        if no <= selesai:
            status_class = "done"
            status_label = "Selesai"
            badge_content = "✓"
        elif no == selesai + 1:
            status_class = "current"
            status_label = "Sekarang"
            badge_content = str(no)
        else:
            status_class = "pending"
            status_label = "Belum"
            badge_content = str(no)

        with cols[idx % 2]:
            st.markdown(f"""
                <div class="step-card {status_class}">
                    <div class="step-badge {status_class}">{badge_content}</div>
                    <div class="step-body">
                        <div class="step-header">
                            <span class="step-title">{step["judul"]}</span>
                            <span class="step-status">{status_label}</span>
                        </div>
                        <div class="step-text">{step["deskripsi"]}</div>
                    </div>
                </div>
            """, unsafe_allow_html=True)

with col_aksi:
    st.markdown('<div class="finish-btn">', unsafe_allow_html=True)
    if st.button("Selesai Pengolahan", use_container_width=True):
        st.session_state.jumlah_selesai = total_langkah
        st.success("Yeay! Pengolahan selesai.")
        # TODO: Update status menjadi 'selesai' di database PostgreSQL
        st.rerun()
    st.markdown('</div>', unsafe_allow_html=True)