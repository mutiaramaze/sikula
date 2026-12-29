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
    },
    {
        "ikon": "🌱",
        "warna": "#fff0d9",
        "nama": "Pengomposan Skala Rumah",
        "ket": "Mengubah sisa dapur dan daun kering menjadi pupuk alami yang menyuburkan tanah",
        "latar_belakang": (
            "Sampah organik rumah tangga—seperti sisa sayuran, kulit buah, dan dedaunan kering—"
            "merupakan jenis limbah yang paling banyak dihasilkan setiap hari. Sayangnya, saat "
            "tercampur dengan sampah lain dan dibuang ke Tempat Pembuangan Akhir (TPA), limbah ini "
            "akan membusuk tanpa oksigen dan melepaskan gas metana. Pengomposan adalah proses "
            "penguraian alami bahan organik oleh mikroorganisme (bakteri, jamur, dan organisme tanah) "
            "dalam kondisi cukup udara dan lembap, sehingga menghasilkan humus atau pupuk kompos "
            "yang aman bagi tanaman."
        ),
        "alasan": [
            "**Mengurangi volume sampah dari sumbernya:** Dengan mengomposkan sisa dapur di rumah, porsi sampah yang harus diangkut dan dibuang ke TPA berkurang drastis setiap harinya.",
            "**Mencegah emisi gas metana:** Penguraian aerob (dengan cukup oksigen) dalam proses pengomposan membantu mencegah terbentuknya gas metana yang biasa muncul dari tumpukan sampah organik di TPA.",
            "**Memperbaiki kualitas tanah yang kritis:** Penggunaan pupuk kimia berlebihan dapat membuat tanah menjadi keras dan miskin unsur hara. Kompos membantu mengembalikan bahan organik alami ke dalam tanah.",
            "**Praktis dan minim biaya:** Pengomposan bisa dilakukan di pekarangan kecil maupun menggunakan komposter tertutup (seperti ember bertumpuk atau takakura) di teras rumah.",
        ],
        "benefit": [
            "**Menghasilkan pupuk organik gratis:** Kompos matang kaya akan nutrisi yang membantu akar tanaman tumbuh lebih kuat dan sehat.",
            "**Meningkatkan daya serap air tanah:** Tanah yang dicampur kompos menjadi lebih gembur dan mampu menahan kelembapan lebih lama, sehingga frekuensi penyiraman bisa berkurang.",
            "**Menghemat pengeluaran rumah tangga:** Mengurangi kebutuhan membeli pupuk kimia maupun media tanam tambahan untuk kebun atau tanaman hias di rumah.",
            "**Tidak berbau jika dikelola dengan benar:** Dengan keseimbangan bahan hijau (basah/sisa sayur) dan bahan cokelat (kering/daun atau kardus polos) serta sirkulasi udara yang baik, kompos justru beraroma seperti tanah hutan yang segar.",
        ],
        "contoh_cocok": [
            "Bahan hijau (kaya nitrogen): sisa sayur, kulit buah, potongan rumput segar, ampas kopi, dan ampas teh.",
            "Bahan cokelat (kaya karbon): daun kering, ranting kecil, serbuk gergaji kayu alami, dan potongan kardus/kertas cokelat polos tanpa lapisan plastik.",
            "Cangkang telur yang sudah dicuci dan diremukkan halus.",
        ],
        "contoh_tidak_cocok": [
            "Sisa daging, tulang, ikan, dan produk susu (berpotensi memicu bau menyengat dan mengundang hama).",
            "Minyak goreng bekas, lemak, atau sisa makanan yang sangat berminyak.",
            "Kotoran hewan peliharaan (seperti kucing atau anjing) karena berisiko membawa parasit dan patogen.",
            "Kertas berlapis lilin/plastik, puntung rokok, serta tanaman yang sedang terkena penyakit atau pestisida.",
        ],
        "sumber": [
            "Kementerian Lingkungan Hidup dan Kehutanan (KLHK) RI / SIPSN — Panduan dan informasi pengelolaan sampah organik rumah tangga.",
            "US Environmental Protection Agency (EPA) — *Composting at Home* (prinsip dasar keseimbangan bahan hijau dan cokelat serta manfaat kompos bagi tanah).",
            "FAO (Food and Agriculture Organization) — Publikasi teknis pengomposan skala kecil (*On-farm Composting Methods*).",
        ],
    },
    {
        "ikon": "🧱",
        "warna": "#e8effd",
        "nama": "Pengolahan Plastik Jadi Ecobrick",
        "ket": "Mengemas limbah plastik sekali pakai yang bersih dan kering menjadi bata ramah lingkungan",
        "latar_belakang": (
            "Plastik sekali pakai—seperti bungkus makanan ringan, kantong kresek, dan kemasan sachet—"
            "merupakan salah satu jenis sampah anorganik yang paling sulit didaur ulang oleh industri "
            "karena nilainya yang rendah dan sifatnya yang bercampur. Saat dibuang ke alam atau Tempat "
            "Pembuangan Akhir (TPA), plastik membutuhkan ratusan tahun untuk terurai dan berisiko pecah "
            "menjadi mikroplastik yang mencemari tanah serta perairan. Ecobrick adalah solusi sederhana "
            "untuk 'mengunci' limbah plastik tersebut secara aman di dalam botol plastik bekas hingga "
            "menjadi sangat padat dan kuat layaknya batu bata yang dapat digunakan kembali sebagai bahan bangunan modular."
        ),
        "alasan": [
            "**Mencegah pencemaran dan mikroplastik:** Plastik yang dipadatkan di dalam botol tertutup rapat tidak akan terurai menjadi serpihan halus, tidak terbawa air hujan ke sungai, dan tidak mencemari tanah.",
            "**Mengurangi bahaya pembakaran sampah:** Banyak rumah tangga membakar bungkus plastik karena tidak ada yang mau menampungnya, padahal asap pembakaran plastik melepaskan zat kimia beracun ke udara.",
            "**Menangani plastik bernilai rendah:** Kemasan sachet berlapis aluminium atau bungkus camilan sering ditolak oleh pengepul dan bank sampah. Ecobrick menjadi wadah tepat untuk menyelamatkan jenis plastik ini.",
            "**Sangat praktis dilakukan di rumah:** Tidak membutuhkan mesin, listrik, atau bahan kimia—hanya memerlukan botol plastik bekas, tongkat pemadat, dan disiplin memilah plastik bersih serta kering.",
        ],
        "benefit": [
            "**Mengurangi volume sampah plastik di rumah:** Bungkus plastik yang tadinya memakan banyak ruang di tempat sampah dapat dipadatkan menjadi satu botol yang rapi.",
            "**Menjadi bahan baku furnitur dan struktur modular:** Ecobrick yang sudah memenuhi standar kepadatan dapat dirangkai menjadi meja, bangku, pot pembatas taman, hingga dinding bangunan sederhana.",
            "**Awet dan tahan lama:** Karena plastik terlindung di dalam botol, ecobrick tahan air, tidak mudah lapuk, dan dapat digunakan dalam jangka waktu bertahun-tahun.",
            "**Meningkatkan kesadaran konsumsi plastik:** Proses mengumpulkan dan membersihkan plastik sendiri membuat kita lebih sadar seberapa banyak kemasan sekali pakai yang dihasilkan setiap minggu.",
        ],
        "contoh_cocok": [
            "Plastik sekali pakai yang sudah dicuci bersih dan dikeringkan total.",
            "Bungkus makanan ringan, mie instan, permen, dan kemasan sachet (kopi, sampo, detergen).",
            "Kantong plastik/kresek bekas dan potongan plastik mika tipis.",
            "Styrofoam bersih atau sedotan plastik yang sudah dipotong kecil-kecil agar mudah dipadatkan.",
        ],
        "contoh_tidak_cocok": [
            "Plastik yang masih basah, berminyak, atau kotor oleh sisa makanan (memicu jamur dan gas di dalam botol).",
            "Bahan organik seperti sisa makanan, kertas, tisu, atau daun kering.",
            "Material berbahaya atau tajam seperti kaca, logam, paku, dan baterai bekas.",
            "Botol yang tidak padat (masih empuk saat ditekan) karena tidak aman digunakan sebagai bahan bangunan.",
        ],
        "sumber": [
            "Global Ecobrick Alliance (GEA) — *Ecobrick Guide & Standards* (standar kepadatan, kebersihan, dan prinsip penguncian plastik).",
            "Kementerian Lingkungan Hidup dan Kehutanan (KLHK) RI / SIPSN — Informasi komposisi dan pengelolaan sampah plastik rumah tangga.",
            "UNEP (United Nations Environment Programme) — Publikasi dampak pencemaran plastik sekali pakai dan mikroplastik terhadap ekosistem.",
        ],
    },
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