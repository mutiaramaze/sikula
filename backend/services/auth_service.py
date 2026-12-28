import streamlit as st
from backend.database.connection import get_supabase

# ==========================================
# REGISTER
# ==========================================

def register_user(name, email, password):
    supabase = get_supabase()

    name = name.strip()
    email = email.strip().lower()

    # validasi input
    if not name:
        return False, "Nama wajib diisi."

    if len(name) > 20:
        return False, "Nama maksimal 20 karakter."

    if not email or "@" not in email:
        return False, "Format email tidak valid."

    if len(password) < 8:
        return False, "Password minimal 8 karakter."

    try:
        response = supabase.auth.sign_up({
            "email": email,
            "password": password,
            "options": {
                "data": {
                    "full_name": name
                }
            }
        })

        if response.user:
            return True, (
                "Registrasi berhasil! "
                "Silakan periksa email untuk verifikasi."
            )

        return False, "Registrasi gagal."

    except Exception as e:
        print(f"Registration error: {e}")
        return False, "Registrasi gagal. Silakan coba lagi."


# ==========================================
# LOGIN
# ==========================================

def login_user(email, password):
    supabase = get_supabase()

    email = email.strip().lower()

    if not email or not password:
        return False, "Email dan password wajib diisi."

    try:
        response = supabase.auth.sign_in_with_password({
            "email": email,
            "password": password
        })

        if not response.user or not response.session:
            return False, "Login gagal."

        # simpen informasi sesi untuk user
        st.session_state["auth"] = {
            "user_id": response.user.id,
            "email": response.user.email,
            "access_token": response.session.access_token,
            "refresh_token": response.session.refresh_token
        }

        return True, "Login berhasil."

    except Exception as e:
        print(f"Login error: {e}")
        return False, "Email atau password salah."


# ==========================================
# GET CURRENT USER
# ==========================================

def get_current_user():
    auth = st.session_state.get("auth")

    if not auth:
        return None

    return {
        "id": auth["user_id"],
        "email": auth["email"]
    }


# ==========================================
# LOGOUT
# ==========================================

def logout_user():
    auth = st.session_state.get("auth")

    if not auth:
        return False, "Tidak ada sesi aktif."

    try:
        supabase = get_supabase()

        supabase.auth.set_session(
            auth["access_token"],
            auth["refresh_token"]
        )

        supabase.auth.sign_out()

        st.session_state.pop("auth", None)

        return True, "Logout berhasil."

    except Exception as e:
        print(f"Logout error: {e}")

        st.session_state.pop("auth", None)

        return False, "Sesi lokal telah dihapus."


# ==========================================
# RESET PASSWORD
# ==========================================

def reset_password(email):
    supabase = get_supabase()

    email = email.strip().lower()

    if not email or "@" not in email:
        return False, "Format email tidak valid."

    try:
        supabase.auth.reset_password_for_email(email)

        return True, (
            "Permintaan reset password berhasil. "
            "Silakan periksa email Anda."
        )

    except Exception as e:
        print(f"Password reset error: {e}")
        return False, "Gagal mengirim permintaan reset password."