import streamlit as st
from backend.services.auth_service import get_current_user

def require_auth():
    """
    Memastikan pengguna sudah login
    sebelum mengakses halaman aplikasi.
    """

    user = get_current_user()

    if user is None:
        st.warning("Silakan login terlebih dahulu.")
        st.switch_page("pages/login.py")
        st.stop()

    return user