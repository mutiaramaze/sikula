import streamlit as st
from component.sidebar import render_sidebar

st.set_page_config(
    page_title="Sikula - Smart Waste",
    page_icon="static/images/favicon.png",
    layout="wide",
    initial_sidebar_state="collapsed",
)

with open("styles/global.css", encoding="utf-8") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)
ringkasan_analisis = st.Page("pages/ringkasan_analisis.py", title="Ringkasan Analisis")
# lalu masukkan ringkasan_analisis ke list halaman di st.navigation(...)
register = st.Page("pages/register.py", title="Daftar - Sikula Smart Waste", url_path="register", default=True)
login = st.Page("pages/login.py", title="Masuk - Sikula Smart Waste", url_path="login")
homepage = st.Page("pages/homepage.py", title="homepage", url_path="homepage")
input_limbah = st.Page("pages/input_limbah.py", title="Input Limbah", url_path="input_limbah")
load_analysis = st.Page("pages/load_analysis.py", title= "Analisis KULA", url_path="load_analysis")
sum_analysis = st.Page("pages/sum_analysis.py", title="Ringkasan Analisis", url_path="ringkasan_analisis")
history = st.Page("pages/history.py", title="history", url_path="history")
education = st.Page("pages/education.py", title="education", url_path="education")
settings = st.Page("pages/settings.py", title="Pengaturan", url_path="settings")
detail_pengolahan = st.Page("pages/detail_pengolahan.py", title="Detail Pengolahan", url_path="detail_pengolahan")

pg = st.navigation(
    [register, login, homepage, input_limbah,sum_analysis,load_analysis, history, detail_pengolahan, education, settings,ringkasan_analisis],
    position="hidden",
)
if pg != register and pg != login:
    with open("styles/sidebar.css", encoding="utf-8") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)
    render_sidebar(homepage, history, education, settings)
pg.run()