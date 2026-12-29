import streamlit as st

from backend.auth import register_user

with open("styles/auth.css", encoding="utf-8") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

kiri, kanan = st.columns([0.44, 0.56], gap="small")

with kiri:
    st.markdown(
        """
<div class="panel-kiri">
<div class="grup-lingkaran">
<img src="/app/static/images/round-thick.png" class="ring ring-thick" alt="">
<img src="/app/static/images/round-thin.png" class="ring ring-thin" alt="">
<img src="/app/static/images/round-medium.png" class="ring ring-medium" alt="">
</div>
<div class="brand">
<div class="kotak-logo">
<img src="/app/static/images/logo.svg" class="logo-img" alt="Logo Sikula">
</div>
<div>
<div class="nama-brand">Sikula</div>
<div class="sub-brand">SMART WASTE</div>
</div>
</div>
<div class="konten-kiri">
<span class="badge">LANGKAH KECIL, DAMPAK BESAR</span>
<h1 class="judul-utama">Perubahan besar<br/>dimulai dari<br/>kebiasaan kecil.</h1>
<p class="deskripsi">Pilah limbah dari rumah, pelajari cara mengolahnya, dan lihat dampak dari kebiasaan baikmu.</p>
</div>
<div class="daftar-langkah">
<div class="kartu-langkah">
<div class="nomor-langkah">01</div>
<div class="judul-langkah">Pilah limbah</div>
</div>
<div class="kartu-langkah">
<div class="nomor-langkah">02</div>
<div class="judul-langkah">Pantau dampak</div>
</div>
<div class="kartu-langkah">
<div class="nomor-langkah">03</div>
<div class="judul-langkah">Belajar daur ulang</div>
</div>
</div>
</div>
""",
        unsafe_allow_html=True,
    )

with kanan:
    with st.container(border=True):
        st.markdown(
            """
<div class="header-card">
<div class="label-atas">DAFTAR</div>
<h2 class="judul-card">Buat akun Sikula</h2>
<p class="subjudul-card">Mulai catat limbah dan bangun kebiasaan baik dari rumah.</p>
</div>
""",
            unsafe_allow_html=True,
        )

        with st.form("register_form", border=False):
            nama = st.text_input("Nama lengkap", placeholder="Masukkan nama lengkap")
            email = st.text_input("Email", placeholder="nama@contoh.com")
            password = st.text_input("Kata sandi", type="password", placeholder="Buat kata sandi")
            st.markdown('<p class="teks-bantuan">Gunakan minimal 8 karakter.</p>', unsafe_allow_html=True)
            konfirmasi = st.text_input("Konfirmasi kata sandi", type="password", placeholder="Ulangi kata sandi")

            tombol = st.form_submit_button("Buat akun", use_container_width=True)
            if tombol:
                if nama.strip() == "":
                    st.error("Nama lengkap wajib diisi.")
                elif "@" not in email or "." not in email:
                    st.error("Masukkan email yang valid.")
                elif len(password) < 8:
                    st.error("Kata sandi minimal 8 karakter.")
                elif password != konfirmasi:
                    st.error("Konfirmasi kata sandi tidak cocok.")
                else:
                    if register_user(nama, email, password):
                        st.success("Akun berhasil dibuat. Silakan masuk.")
                    else:
                        st.error("Email sudah terdaftar.")

        st.markdown('<hr class="garis-pemisah" />', unsafe_allow_html=True)
        teks_footer, link_footer = st.columns([1.4, 0.6], gap="small")
        with teks_footer:
            st.markdown('<p class="teks-footer">Sudah punya akun?</p>', unsafe_allow_html=True)
        with link_footer:
            st.page_link("pages/login.py", label="Masuk")