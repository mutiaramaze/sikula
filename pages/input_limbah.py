import streamlit as st

with open("styles/input_limbah.css", encoding="utf-8") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# State untuk menyimpan foto & toggle kamera
if "foto_limbah" not in st.session_state:
    st.session_state.foto_limbah = []
if "buka_kamera" not in st.session_state:
    st.session_state.buka_kamera = False

if st.button("", icon=":material/close:", key="btn_tutup", help="Kembali ke Beranda"):
    st.switch_page("pages/homepage.py")

# --- LAYOUT 2 KOLOM ---
col_kiri, col_kanan = st.columns([1, 1.15], gap="large")

with col_kiri:
    st.markdown("""
        <div class="input-title">Limbah apa yang kamu punya?</div>
        <div class="input-subtitle">Jawab singkat, AI akan menyusun cara pengolahan terbaik.</div>
    """, unsafe_allow_html=True)

    # Hitung jumlah foto yang diunggah (maksimal 4)
    uploaded_files = st.file_uploader(
        "Unggah atau tarik foto ke sini (JPG atau PNG, maksimal 4 foto)",
        type=["jpg", "jpeg", "png"],
        accept_multiple_files=True,
        label_visibility="collapsed",
        key="uploader_limbah",
    )

    if uploaded_files and len(uploaded_files) > 4:
        st.warning("Maksimal 4 foto saja ya. Hanya 4 foto pertama yang akan dipakai.")
        uploaded_files = uploaded_files[:4]

    jumlah_foto = len(uploaded_files) if uploaded_files else 0
    if st.session_state.foto_limbah:
        jumlah_foto = min(4, jumlah_foto + len(st.session_state.foto_limbah))

    st.markdown(f"""
        <div class="field-label-row">
            <span class="field-label">Foto limbah</span>
            <span class="field-counter">{jumlah_foto} / 4</span>
        </div>
    """, unsafe_allow_html=True)

    # Preview foto jika sudah ada
    if uploaded_files:
        preview_cols = st.columns(4)
        for idx, file in enumerate(uploaded_files):
            with preview_cols[idx]:
                st.image(file, use_container_width=True)

    # Tombol buka/tutup kamera
    with st.container(key="cam-btn"):
        if st.button("Ambil foto dengan kamera", icon=":material/photo_camera:", use_container_width=True):
            st.session_state.buka_kamera = not st.session_state.buka_kamera

    if st.session_state.buka_kamera:
        foto_kamera = st.camera_input("Arahkan kamera ke limbah", label_visibility="collapsed")
        if foto_kamera and len(st.session_state.foto_limbah) < 4:
            st.session_state.foto_limbah.append(foto_kamera)
            st.success("Foto dari kamera berhasil ditambahkan!")

with col_kanan:
    # 1. Pilih Kategori
    st.markdown('<div class="field-label field-label-mb">Pilih kategori</div>', unsafe_allow_html=True)
    kategori = st.pills(
        "Pilih kategori",
        options=["Plastik", "Organik", "Elektronik", "Lainnya"],
        default="Plastik",
        label_visibility="collapsed",
    )

    # 2. Ceritakan Kondisi Limbah
    st.markdown('<div class="field-label field-label-deskripsi">Ceritakan kondisi limbah</div>', unsafe_allow_html=True)
    deskripsi = st.text_area(
        "Ceritakan kondisi limbah",
        placeholder="Contoh: Botol minuman plastik, sudah dicuci, sekitar 8 buah..",
        height=130,
        label_visibility="collapsed",
    )

    # 3. Perkiraan berat & Kondisi
    col_berat, col_kondisi = st.columns(2, gap="medium")
    with col_berat:
        st.markdown('<div class="field-label field-label-mb">Perkiraan berat (kg)</div>', unsafe_allow_html=True)
        berat = st.number_input(
            "Perkiraan berat (kg)",
            min_value=0.0,
            step=0.1,
            format="%.1f",
            label_visibility="collapsed",
        )
    with col_kondisi:
        st.markdown('<div class="field-label field-label-mb">Kondisi</div>', unsafe_allow_html=True)
        kondisi = st.selectbox(
            "Kondisi",
            options=["Bersih & kering", "Kotor / basah", "Campuran", "Rusak / pecah"],
            label_visibility="collapsed",
        )

    st.write("")
    # 4. Tombol Submit
    if st.button("Temukan cara pengolahan", type="primary", use_container_width=True):
        if not deskripsi.strip() and jumlah_foto == 0:
            st.warning("Unggah minimal 1 foto atau ceritakan kondisi limbahmu terlebih dahulu.")
        else:
            semua_foto = (list(uploaded_files or []) + list(st.session_state.foto_limbah))[:4]
            foto_data = [{"bytes": f.getvalue()} for f in semua_foto]
            st.session_state["data_limbah"] = {
                "kategori": kategori,
                "berat": berat,
                "kondisi": kondisi,
                "deskripsi": deskripsi,
                "jumlah_foto": len(foto_data),
                "foto": foto_data
            }
            st.session_state.pop("rekomendasi_aktif", None)
            st.session_state.pop("langkah_selesai", None)
            st.session_state.foto_limbah = []
            st.session_state.buka_kamera = False
            st.session_state["analisis_selesai"] = False
            st.switch_page("pages/load_analysis.py")