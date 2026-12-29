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
        <div class="empty-state">BELUM ADA LIMBAH YANG MAU KAMU KELOLA</div>
    """, unsafe_allow_html=True)

    if st.button("Yuk kelola limbahmu disni", key="kelola_limbah"):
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

        