import streamlit as st
from pathlib import Path

css = (Path(__file__).parent.parent / "styles" / "education.css").read_text(encoding="utf-8")
st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)

st.markdown("""<p class="kecil">Jelajahi Sikula</p><p class="judul">Edukasi</p>
<p class="sub">Belajar, praktikkan, bagikan.</p>
<p class="slogan">Pengetahuan untuk bumi yang lebih baik.</p>""", unsafe_allow_html=True)

KELAS = [
    {
        "ikon": "🐛",
        "warna": "#e6f4ea",
        "nama": "Pemanfaatan Maggot (BSF)",
        "ket": "Pengurai alami sampah organik yang cepat dan bernilai guna",
        "latar_belakang": (
            "Sebagian besar sampah rumah tangga harian berupa limbah organik, terutama sisa makanan, "
            "sayuran, dan buah-buahan. Jika tidak dikelola sejak dari rumah, sampah ini cepat membusuk, "
            "menimbulkan bau, serta memperberat beban Tempat Pembuangan Akhir (TPA). "
            "Selain metode pengomposan biasa, salah satu solusi biologis yang semakin banyak diterapkan adalah "
            "menggunakan maggot—yaitu fase larva dari lalat Black Soldier Fly (Hermetia illucens). "
            "Berbeda dengan lalat rumah, lalat BSF dewasa tidak membawa penyakit dan tidak tertarik "
            "hinggap pada makanan manusia karena hanya fokus berkembang biak."
        ),
        "alasan": [
            "**Penguraian jauh lebih cepat:** Maggot memiliki nafsu makan tinggi terhadap bahan organik basah, sehingga volume sisa dapur dapat berkurang secara signifikan dalam hitungan hari dibanding pengomposan konvensional yang memakan waktu berminggu-minggu.",
            "**Mengurangi emisi gas berbahaya:** Sampah organik yang tertimbun di TPA tanpa oksigen menghasilkan gas metana (gas rumah kaca). Mengolahnya dengan maggot membantu mencegah penumpukan anaerob tersebut.",
            "**Menekan bau dan risiko hama:** Sisa makanan yang segera diurai maggot tidak sempat membusuk terlalu lama, sehingga bau tidak sedap berkurang dan lalat rumah biasa cenderung tidak berkembang biak di media yang sama.",
            "**Cocok untuk ruang terbatas:** Untuk skala rumah tangga, budidaya dan pengolahan dengan maggot tidak memerlukan lahan luas—cukup menggunakan wadah tertutup atau biopond sederhana yang memiliki sirkulasi udara.",
        ],
        "benefit": [
            "**Mengurangi volume sampah rumah tangga:** Sisa dapur harian berubah dari limbah yang dibuang menjadi material yang terkelola tuntas.",
            "**Menghasilkan kasgot (bekas maggot):** Sisa hasil uraian dan kotoran maggot berbentuk remahan seperti tanah yang kaya unsur hara dan dapat dimanfaatkan langsung sebagai pupuk organik tanaman.",
            "**Sumber protein alami:** Maggot yang sudah dipanen memiliki kandungan protein tinggi sehingga cocok dijadikan pakan ternak seperti unggas, lele, atau ikan hias.",
            "**Mendukung ekonomi sirkular di rumah:** Sampah dapur tidak lagi sekadar dibuang, melainkan diputar kembali menjadi pupuk tanaman atau bahan pakan yang bermanfaat.",
        ],
        "contoh_cocok": [
            "Sisa sayur dan buah-buahan (kulit pisang, potongan wortel, daun layu).",
            "Sisa makanan dapur seperti nasi basi, roti, dan ampas tahu.",
            "Ampas kopi dan daun teh bekas (dalam jumlah wajar).",
            "Sisa makanan basah yang sudah dingin dan tidak tercampur plastik.",
        ],
        "contoh_tidak_cocok": [
            "Limbah non-organik seperti plastik, kaca, karet, atau aluminium foil.",
            "Tulang besar atau cangkang keras yang tidak dapat dicerna maggot.",
            "Minyak goreng bekas dalam jumlah banyak serta makanan yang terlalu berminyak atau terlalu asin.",
            "Limbah berbahaya (B3) seperti sisa bahan kimia pembersih atau obat-obatan.",
        ],
        "sumber": [
            "Eawag (Swiss Federal Institute of Aquatic Science and Technology) — *Black Soldier Fly Biowaste Processing: A Step-by-Step Guide* (panduan ilmiah pengolahan sampah organik dengan BSF).",
            "Kementerian Lingkungan Hidup dan Kehutanan (KLHK) RI / SIPSN — Informasi dan kebijakan pengelolaan sampah organik rumah tangga.",
            "FAO (Food and Agriculture Organization) — Publikasi mengenai potensi *Hermetia illucens* (BSF) dalam pakan ternak dan pengurangan limbah pangan.",
        ],
    }
]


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
        st.markdown("### Contoh Sampah")
        col_ya, col_no = st.columns(2, gap="medium")
        with col_ya:
            st.markdown("**Cocok untuk Maggot**")
            for s in item.get("contoh_cocok", []):
                st.markdown(f"- {s}")
        with col_no:
            st.markdown("**Tidak Cocok**")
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