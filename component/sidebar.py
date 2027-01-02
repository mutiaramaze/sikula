import streamlit as st


def render_sidebar(
    halaman_beranda,
    halaman_riwayat,
    halaman_edukasi,
    halaman_pengaturan,
    nama_user="Azzam SSR",
    level_user="Eco Explorer",
    inisial="AS",
):
    if not nama_user or not str(nama_user).strip():
        nama_user = "Azzam SSR"
    if not level_user or not str(level_user).strip():
        level_user = "Eco Explorer"
    if not inisial or not str(inisial).strip():
        inisial = "AS"

    with st.sidebar:
        st.markdown(
            """<div class="sidebar-brand">
<div class="sidebar-logo-box">
<img src="/app/static/images/logo.svg" class="sidebar-logo-img" alt="Logo Sikula">
</div>
<div>
<div class="sidebar-brand-name">Sikula</div>
<div class="sidebar-brand-sub">SMART WASTE</div>
</div>
</div>""",
            unsafe_allow_html=True,
        )

        st.markdown('<div class="sidebar-label">MENU UTAMA</div>', unsafe_allow_html=True)
        with st.container(key="nav-beranda"):
            st.page_link(halaman_beranda, label="Beranda", use_container_width=True)
        with st.container(key="nav-riwayat"):
            st.page_link(halaman_riwayat, label="Riwayat", use_container_width=True)
        with st.container(key="nav-edukasi"):
            st.page_link(halaman_edukasi, label="Edukasi", use_container_width=True)

        st.markdown('<div class="sidebar-spacer"></div>', unsafe_allow_html=True)

        st.markdown(
            f"""<a href="/settings" target="_self" class="profile-card">
<div class="profile-avatar">{inisial}</div>
<div class="profile-info">
<div class="profile-name">{nama_user}</div>
<div class="profile-level">{level_user}</div>
</div>
<div class="profile-arrow">›</div>
</a>""",
            unsafe_allow_html=True,
        )

        if st.button("Keluar", icon=":material/logout:", key="btn_logout", use_container_width=True):
            st.session_state.clear()
            st.switch_page("pages/login.py")