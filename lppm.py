import streamlit as st
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib import styles
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import cm

# =========================
# FUNCTION PDF
# =========================
def generate_pdf(data):
    file_name = "pengesahan.pdf"

    doc = SimpleDocTemplate(
        file_name,
        rightMargin=3*cm,
        leftMargin=4*cm,
        topMargin=3*cm,
        bottomMargin=3*cm
    )

    style = styles.getSampleStyleSheet()
    center = ParagraphStyle(name="center", alignment=TA_CENTER)

    content = []

    # JUDUL
    content.append(Paragraph("<b>HALAMAN PENGESAHAN</b>", center))
    content.append(Paragraph("<b>LAPORAN HASIL PENELITIAN</b>", center))
    content.append(Spacer(1, 20))

    content.append(Paragraph("Diajukan kepada STMIK AMIKOM Surakarta", style["Normal"]))
    content.append(Paragraph("Melalui Lembaga Penelitian dan Pengabdian kepada Masyarakat", style["Normal"]))
    content.append(Spacer(1, 20))

    # ISI
    isi = [
        ["Judul", data["judul"]],
        ["Skema Penelitian", data["skema"]],
        ["", ""],
        ["Ketua Peneliti", ""],
        ["Nama", data["nama"]],
        ["NIDN", data["nidn"]],
        ["Jabatan Fungsional", data["jabatan"]],
        ["Program Studi", data["prodi"]],
        ["E-mail", data["email"]],
        ["", ""],
        ["Anggota Peneliti", data["anggota"]],
        ["", ""],
        ["Pendanaan Penelitian", ""],
        ["Sumber Dana", data["sumber_dana"]],
        ["Dana Usulan", data["dana"]],
        ["Durasi", data["durasi"]],
    ]

    table = Table(isi, colWidths=[6*cm, 8*cm])
    table.setStyle(TableStyle([
        ('VALIGN',(0,0),(-1,-1),'TOP'),
    ]))

    content.append(table)
    content.append(Spacer(1, 40))

    # TTD
    ttd = [
        ["Mengetahui,", "Ketua Peneliti"],
        ["Kepala LPPM", ""],
        ["\n\n\n(........................)", "\n\n\n(........................)"],
        [data["kepala_lppm"], data["nama"]],
        [data["nik"], data["nidn"]],
    ]

    table_ttd = Table(ttd, colWidths=[8*cm, 8*cm])
    table_ttd.setStyle(TableStyle([
        ('ALIGN',(0,0),(-1,-1),'CENTER')
    ]))

    content.append(Paragraph(f"{data['kota']}, {data['tanggal']}", style["Normal"]))
    content.append(Spacer(1, 20))
    content.append(table_ttd)

    doc.build(content)

    return file_name

# =========================
# UI STREAMLIT
# =========================
st.title("📄 Generator Halaman Pengesahan")

st.subheader("📝 Input Data")

judul = st.text_area("Judul Penelitian")
skema = st.text_input("Skema Penelitian")

nama = st.text_input("Nama Ketua Peneliti")
nidn = st.text_input("NIDN")
jabatan = st.text_input("Jabatan Fungsional")
prodi = st.text_input("Program Studi")
email = st.text_input("Email")

anggota = st.text_area("Anggota Peneliti (pisahkan dengan enter)")

sumber_dana = st.text_input("Sumber Dana")
dana = st.text_input("Dana Usulan")
durasi = st.text_input("Durasi Penelitian")

kepala_lppm = st.text_input("Nama Kepala LPPM")
nik = st.text_input("NIK Kepala LPPM")

kota = st.text_input("Kota")
tanggal = st.text_input("Tanggal")

# =========================
# BUTTON
# =========================
if st.button("📥 Generate PDF"):
    data = {
        "judul": judul,
        "skema": skema,
        "nama": nama,
        "nidn": nidn,
        "jabatan": jabatan,
        "prodi": prodi,
        "email": email,
        "anggota": anggota,
        "sumber_dana": sumber_dana,
        "dana": dana,
        "durasi": durasi,
        "kepala_lppm": kepala_lppm,
        "nik": nik,
        "kota": kota,
        "tanggal": tanggal
    }

    file = generate_pdf(data)

    with open(file, "rb") as f:
        st.download_button(
            label="⬇️ Download PDF",
            data=f,
            file_name="halaman_pengesahan.pdf",
            mime="application/pdf"
        )
