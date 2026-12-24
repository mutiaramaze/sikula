import streamlit as st

# ===== GAYA TAMPILAN =====
st.markdown(
    """
<style>
/* latar halaman */
.stApp { background: #F7F8F3; }

/* semua kotak yang key-nya diawali "kartu" jadi kotak putih */
[class*="st-key-kartu"] {
    background: #FFFFFF;
    border-radius: 16px;
    padding: 20px;
}

/* tombol utama jadi hijau dan bulat */
[data-testid="stFormSubmitButton"] button {
    background: #153E2C;
    color: #FFFFFF;
    border-radius: 999px;
}
</style>
""",
    unsafe_allow_html=True,
)

# data contoh, nanti diganti data akun yang login
if "nama" not in st.session_state:
    st.session_state.nama = "Azzam SSR"
    st.session_state.email = "nama@contoh.com"

st.title("Pengaturan")
st.caption("Atur akun dan preferensimu.")

with st.container(border=True, key="kartu_profil"):
    st.subheader("Profil")
    with st.form("form_profil", border=False):
        nama = st.text_input("Nama lengkap", value=st.session_state.nama)
        email = st.text_input("Email", value=st.session_state.email)

        if st.form_submit_button("Simpan profil", use_container_width=True):
            if nama.strip() == "":
                st.error("Nama lengkap wajib diisi.")
            elif "@" not in email or "." not in email:
                st.error("Masukkan email yang valid.")
            else:
                st.session_state.nama = nama
                st.session_state.email = email
                st.success("Profil disimpan.")

with st.container(border=True, key="kartu_sandi"):
    st.subheader("Ganti kata sandi")
    with st.form("form_sandi", border=False, clear_on_submit=True):
        lama = st.text_input("Kata sandi lama", type="password")
        baru = st.text_input("Kata sandi baru", type="password")
        ulang = st.text_input("Ulangi kata sandi baru", type="password")

        if st.form_submit_button("Ganti kata sandi", use_container_width=True):
            if lama == "":
                st.error("Kata sandi lama wajib diisi.")
            elif len(baru) < 8:
                st.error("Kata sandi baru minimal 8 karakter.")
            elif baru != ulang:
                st.error("Konfirmasi kata sandi tidak cocok.")
            else:
                st.success("Kata sandi berhasil diubah.")

if st.button("Keluar dari akun", use_container_width=True):
    st.session_state.clear()
    st.switch_page("pages/login.py")