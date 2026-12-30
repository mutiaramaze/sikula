import streamlit as st

with open("styles/homepage.css", encoding="utf-8") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# --- 1. HEADER ATAS ---
st.markdown("""
    <div class="top-label">DASHBOARD SIKULA</div>
    <div class="top-title">Mulai aksi baikmu</div>
""", unsafe_allow_html=True)

# --- 2. HERO BANNER ---
st.markdown("""
    <div class="hero-banner">
        <div class="hero-eyebrow">DAMPAKMU BULAN INI</div>
        <div class="hero-heading">Perubahan besar dimulai dari kebiasaan kecil.</div>
        <p class="hero-sub">
            Kamu telah membantu mengalihkan <b>12,8 kg limbah</b> dari TPA.
            Terus bertumbuh bersama bumi.
        </p>
    </div>
""", unsafe_allow_html=True)

# --- 3. KONTEN UTAMA (2 KOLOM) ---
col_kiri, col_kanan = st.columns([2.2, 1], gap="large")

with col_kiri:
    st.markdown("""
        <div class="section-eyebrow">LANGKAH BERIKUTNYA</div>
        <div class="section-title">Progres Pengolahanmu</div>
    """, unsafe_allow_html=True)

    data_limbah = st.session_state.get("data_limbah") or {}
    rekomendasi = st.session_state.get("rekomendasi_aktif") or {}

    if data_limbah or rekomendasi:
        foto_list = data_limbah.get("foto") or []
        deskripsi = (data_limbah.get("deskripsi") or "").strip()
        judul = rekomendasi.get("judul", "Pengolahan Limbah")
        kategori = rekomendasi.get("kategori", data_limbah.get("kategori", "Lainnya"))
        kondisi = rekomendasi.get("kondisi", data_limbah.get("kondisi", "-"))
        potensi = rekomendasi.get("potensi", "Menunggu estimasi")
        berat = data_limbah.get("berat", 0)
        berat_teks = rekomendasi.get("berat_teks") or (f"{berat} kg" if berat else "-")

        total = len(rekomendasi.get("langkah_list") or [])
        selesai = min(len(st.session_state.get("langkah_selesai") or ()), total)
        persen = int((selesai / total) * 100) if total else 0
        semua_selesai = total > 0 and selesai >= total

        status = "Selesai" if semua_selesai else ("Berjalan" if selesai else "Belum mulai")
        status_cls = "green" if selesai else "neutral"
        catatan = "Siap dijual atau dimanfaatkan." if semua_selesai else "Selesaikan semua langkah terlebih dahulu."

        with st.container(key="progress_card"):
            with st.container(key="pc_top"):
                col_foto, col_info = st.columns([1, 8], gap="small", vertical_alignment="center")
                with col_foto:
                    if foto_list:
                        st.image(foto_list[0]["bytes"], width=64)
                    else:
                        st.markdown('<div class="pc-icon">♻️</div>', unsafe_allow_html=True)
                with col_info:
                    st.markdown(
                        f'<div class="pc-chips">'
                        f'<span class="pc-chip green">{kategori}</span>'
                        f'<span class="pc-chip {status_cls}">{status}</span>'
                        f'<span class="pc-chip green">{potensi}</span>'
                        f'</div>'
                        f'<div class="pc-title">{judul}</div>'
                        f'<div class="pc-meta">{berat_teks} · {kondisi}</div>',
                        unsafe_allow_html=True,
                    )

            st.markdown(
                f'<div class="pc-prog-box">'
                f'<div class="pc-prog-head"><span>{selesai} / {total} langkah</span><span>{persen}%</span></div>'
                f'<div class="pc-prog-track"><div class="pc-prog-fill" style="width: {persen}%;"></div></div>'
                f'</div>',
                unsafe_allow_html=True,
            )

            with st.container(key="pc_footer"):
                col_note, col_btn = st.columns([3, 1.5], gap="small", vertical_alignment="center")
                with col_note:
                    st.markdown(f'<div class="pc-note">{catatan}</div>', unsafe_allow_html=True)
                with col_btn:
                    if st.button("Lanjutkan Langkah →", key="btn_lanjutkan_langkah", disabled=not semua_selesai):
                        st.toast("Semua langkah selesai!")
    else:
        st.markdown('<div class="empty-state">BELUM ADA LIMBAH YANG MAU KAMU KELOLA</div>', unsafe_allow_html=True)
        if st.button("Yuk kelola limbahmu disni!", key="kelola_limbah"):
            st.switch_page("pages/input_limbah.py")

with col_kanan:
    with st.container(key="kula_card"):
        st.markdown("""<div class="kula-top">
        <img src="/app/static/images/kula.svg" class="kula-icon" alt="Ikon KULA">
        <div class="kula-eyebrow">ASISTEN AI · KULA</div>
        <div class="kula-title">Bingung limbah ini diapakan?</div>
        <p class="kula-desc">
        Ceritakan atau foto limbahmu. KULA akan memberi panduan yang paling aman dan tepat.
        </p>
        </div>""", unsafe_allow_html=True)

        if st.button("Tanya KULA", key="tanya_kula", use_container_width=True):
            st.toast("Membuka Asisten AI KULA...")

        st.markdown('<div class="kula-caption">Respons personal dalam kurang dari 1 menit.</div>', unsafe_allow_html=True)