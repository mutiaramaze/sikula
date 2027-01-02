import streamlit as st
from pathlib import Path
from edu_material    import KELAS

css = (Path(__file__).parent.parent / "styles" / "education.css").read_text(encoding="utf-8")
st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)

st.markdown("""<p class="kecil">Jelajahi Sikula</p><p class="judul">Edukasi</p>
<p class="sub">Belajar, praktikkan, bagikan.</p>
<p class="slogan">Pengetahuan untuk bumi yang lebih baik.</p>""", unsafe_allow_html=True)

@st.dialog("Materi Edukasi", width="large")
def buka_materi(item):
    st.markdown(
        f'<div class="atas" style="background:{item["warna"]}; border-radius:16px; padding:24px; text-align:center; margin-bottom:16px;">'
        f'<div class="bulat" style="margin:0 auto; font-size:2rem;">{item["ikon"]}</div></div>',
        unsafe_allow_html=True,
    )
    st.markdown(f"## {item['nama']}")
    st.write(item["ket"])
    st.divider()

  
    st.write(item["latar_belakang"])

    st.markdown("### Kenapa harus diolah?")
    for poin in item["alasan"]:
        st.markdown(f"- {poin}")

    st.markdown("### Apa saja benefitnya?")
    for poin in item["benefit"]:
        st.markdown(f"- {poin}")

    if item.get("contoh_cocok") or item.get("contoh_tidak_cocok"):
        st.markdown("### Contoh Bahan")
        col_ya, col_no = st.columns(2, gap="medium")
        with col_ya:
            st.markdown("**Bahan yang Sesuai**")
            for s in item.get("contoh_cocok", []):
                st.markdown(f"- {s}")
        with col_no:
            st.markdown("**Bahan yang Tidak Sesuai**")
            for s in item.get("contoh_tidak_cocok", []):
                st.markdown(f"- {s}")

    if item.get("sumber"):
        st.divider()
        st.markdown("### Sumber & Referensi")
        for ref in item["sumber"]:
            st.caption(f"• {ref}")

    st.write("")
    if st.button("Tutup", type="primary", use_container_width=True):
        st.rerun()


kolom = st.columns(3, gap="medium")
for i, item in enumerate(KELAS):
    with kolom[i % 3]:
        with st.container(key=f"kelas_{i}"):
            st.markdown(
                f'<div class="atas" style="background:{item["warna"]}"><div class="bulat">{item["ikon"]}</div></div>'
                f'<div class="isi"><p class="nama">{item["nama"]}</p><p class="ket">{item["ket"]}</p></div>',
                unsafe_allow_html=True,
            )
            if st.button("Mulai belajar →", key=f"mulai_{i}", use_container_width=True):
                buka_materi(item)