import streamlit as st
import html

with open("styles/detail_pengolahan.css", encoding="utf-8") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

if st.button("", icon=":material/close:", key="tutup", help="Kembali ke Beranda"):
    st.switch_page("pages/history.py")

# --- DATA DUMMY LANGKAH (nanti ganti dengan data dari AI / PostgreSQL) ---
default_data = {
    "id": "pembuatan-kompos",
    "eyebrow": "REKOMENDASI DISETUJUI",
    "judul": "Membuat Kompos Sederhana",
    "kategori": "Plastik",
    "berat_brng": "2,5 kg",
    "kondisi": "Bersih & kering",
    "potensi": "Potensi Rp 8.750 - Rp 15.000", 
    "langkah_list" : [
        {
            "no": 1,
            "judul": "Siapkan alat dan bahan",
            "deskripsi": "Siapkan 1 botol plastik 1,5 liter, cutter atau gunting, paku, kain flanel sepanjang 20 cm, tanah, dan bibit seperti kangkung atau selada.",
        },
        {
            "no": 2,
            "judul": "Cuci dan keringkan botol",
            "deskripsi": "Lepas label, bilas bagian dalam sampai tidak lengket, lalu keringkan agar pot tidak berbau atau berjamur.",
        },
        {
            "no": 3,
            "judul": "Tandai garis potong",
            "deskripsi": "Buat garis melingkar di tengah botol dengan spidol. Bagian atas akan jadi wadah tanam, bagian bawah jadi wadah air.",
        },
        {
            "no": 4,
            "judul": "Potong botol jadi dua",
            "deskripsi": "Potong pelan mengikuti garis, menjauhi arah tangan. Rapikan tepi yang tajam. Anak-anak perlu didampingi orang dewasa.",
        },
        {
            "no": 5,
            "judul": "Lubangi tutup botol",
            "deskripsi": "Letakkan tutup di atas alas kayu, lalu buat lubang di tengahnya dengan paku yang dipanaskan. Pegang paku dengan tang dan buka jendela. Pastikan didampingi orang dewasa.",
        },
        {
            "no": 6,
            "judul": "Pasang sumbu kain",
            "deskripsi": "Masukkan kain flanel lewat lubang tutup dan buat simpul agar tidak lepas. Sisakan ujung panjang di kedua sisi.",
        },
        {
            "no": 7,
            "judul": "Rakit pot dan wadah air",
            "deskripsi": "Isi bagian bawah dengan air. Balik bagian atas dan masukkan ke dalamnya sampai ujung sumbu terendam.",
        },
        {
            "no": 8,
            "judul": "Isi tanah dan tanam",
            "deskripsi": "Isi bagian atas dengan tanah di sekitar sumbu, tanam bibit, siram sedikit, lalu taruh di tempat yang terkena matahari.",
        },
        {
             "no": 9,
             "judul": "Unggah bukti pengolahanmu",
             "deskripsi": "Foto hasil pilahanmu sebagai bukti pengerjaan yang kamu lakukan"
        },
    ],
}

data = st.session_state.get("rekomendasi_aktif", default_data)
data_id = str(data.get("id") or data.get("judul", default_data["id"]))
langkah_list = data.get("langkah_list") or default_data["langkah_list"]
total = len(langkah_list)

# reset state otomatis kalau rekomendasi berganti
if st.session_state.get("rencana_aktif_id") != data_id:
    st.session_state["rencana_aktif_id"] = data_id
    st.session_state["langkah_selesai"] = set()
    st.session_state["bukti_foto"] = None
    st.session_state["buka_upload"] = False
    st.session_state["lihat_contoh"] = False

selesai_set = st.session_state.setdefault("langkah_selesai", set())
selesai = len(selesai_set)
persen = int((selesai / total) * 100) if total > 0 else 0

aktif_no = next(
    (int(s.get("no", i + 1)) for i, s in enumerate(langkah_list) if int(s.get("no", i + 1)) not in selesai_set),
    None,
)

# sum card simpel
with st.container(key="summary_card"):
    eyebrow = html.escape(str(data.get("eyebrow", "REKOMENDASI DISETUJUI")))
    judul = html.escape(str(data.get("judul", default_data["judul"])))
    kategori = html.escape(str(data.get("kategori", "Plastik")))
    berat_brng = html.escape(str(data.get("berat_brng", "2,5 kg")))
    kondisi = html.escape(str(data.get("kondisi", "Bersih & kering")))
    potensi = html.escape(str(data.get("potensi", default_data["potensi"])))

    st.markdown(
        '<div class="dp-sum-top">'
        # f'<div class="dp-sum-icon">{gambar}</div>'
        '<div class="dp-sum-main">'
        f'<div class="dp-sum-eyebrow">{eyebrow}</div>'
        f'<div class="dp-sum-title">{judul}</div>'
        '<div class="dp-chips">'
        f'<span class="dp-chip green">{kategori}</span>'
        f'<span class="dp-chip green">{berat_brng}</span>'
        f'<span class="dp-chip green">{kondisi}</span>'
        f'<span class="dp-chip green">{potensi}</span>'
        '</div></div></div>'
        '<div class="dp-prog-head">'
        f'<span>{selesai} dari {total} langkah selesai</span>'
        f'<span>{persen}%</span>'
        '</div>'
        '<div class="dp-prog-track">'
        f'<div class="dp-prog-fill" style="width: {persen}%;"></div>'
        '</div>',
        unsafe_allow_html=True,
    )

# --- 2. GRID 2 KOLOM KARTU LANGKAH (FULL WIDTH) ---
cols = st.columns(2, gap="medium")
for idx, step in enumerate(langkah_list):
    no = int(step.get("no", idx + 1))
    is_done = no in selesai_set
    is_active = no == aktif_no
    is_last = idx == total - 1
    state_cls = "is-done" if is_done else ("is-active" if is_active else "is-pending")
    badge_txt = "&#10003;" if is_done else str(no)

    step_judul = html.escape(str(step.get("judul", "")))
    step_desc = html.escape(str(step.get("deskripsi", "")))

    with st.container(key=f"step_card_{no}"):
        col_info, col_btn = st.columns(
            [4.9, 1.3],
            gap="small",
            vertical_alignment="top" if is_last else "center",
        )

    with col_info:
        st.markdown(
                f'<div class="dp-step-row {state_cls}">'
                f'<div class="dp-badge {state_cls}">{badge_txt}</div>'
                '<div class="dp-step-body">'
                f'<div class="dp-step-title">{step_judul}</div>'
                f'<div class="dp-step-desc">{step_desc}</div>'
                '</div></div>',
                unsafe_allow_html=True,
            )

        # upload bukti
        if is_last:
            with st.container(key="bukti_box"):
                    b_teks, b_upload, b_contoh = st.columns(
                        [2.7, 1.0, 1.0], gap="small", vertical_alignment="center"
                    )
                    with b_teks:
                        bukti = st.session_state.get("bukti_foto")
                        if bukti:
                            nama_safe = html.escape(str(bukti["nama"]))
                            teks_kiri = f"Bukti terunggah: <b>{nama_safe}</b>"

                    with b_upload:
                        if st.button("Upload foto", key="btn_upload_foto", use_container_width=True):
                            st.session_state["buka_upload"] = not st.session_state.get("buka_upload", False)
                            st.session_state["lihat_contoh"] = False
                            st.rerun()

            if st.session_state.get("buka_upload"):
                    uploaded = st.file_uploader(
                        "Pilih foto bukti",
                        type=["jpg", "jpeg", "png"],
                        key="uploader_bukti_step",
                        label_visibility="collapsed",
                    )
                    if uploaded:
                        st.session_state["bukti_foto"] = {
                            "nama": uploaded.name,
                            "bytes": uploaded.getvalue(),
                        }
                        st.session_state["buka_upload"] = False
                        st.rerun()

    with col_btn:
            if is_done:
                if st.button("✓ Selesai", key=f"btn_undo_{no}", use_container_width=True):
                    selesai_set.discard(no)
                    st.rerun()
            else:
                if st.button("Tandai selesai", key=f"btn_done_{no}", use_container_width=True):
                    selesai_set.add(no)
                    st.rerun()