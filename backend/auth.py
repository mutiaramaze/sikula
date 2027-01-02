import bcrypt
import psycopg
import streamlit as st

from backend.db import get_conn


def register_user(name, email, password):
    """Simpan akun baru. Hasilnya False kalau email sudah dipakai."""
    hashed = bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()
    try:
        with get_conn() as conn:
            conn.execute(
                "INSERT INTO users (name, email, password_hash) VALUES (%s, %s, %s)",
                (name.strip(), email.strip().lower(), hashed),
            )
        return True
    except psycopg.errors.UniqueViolation:
        return False


def login_user(email, password):
    """Hasilnya data user kalau email dan kata sandi cocok, selain itu None."""
    with get_conn() as conn:
        user = conn.execute(
            "SELECT id, name, email, password_hash FROM users WHERE email = %s",
            (email.strip().lower(),),
        ).fetchone()
    if user and bcrypt.checkpw(password.encode(), user["password_hash"].encode()):
        del user["password_hash"]
        return user
    return None


def require_login():
    """Taruh di awal halaman yang hanya boleh dibuka setelah login."""
    if "user_id" not in st.session_state:
        st.switch_page("pages/login.py")
