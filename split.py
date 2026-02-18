from PyPDF2 import PdfReader, PdfWriter
import os

input_pdf = "keuangan_bandung.pdf"
output_folder = "hasil"
os.makedirs(output_folder, exist_ok=True)

reader = PdfReader(input_pdf)

# ==============================
# DAFTAR PEMBAGIAN HALAMAN
# ==============================
# tulis sesuai kebutuhan

def halaman(a, b):
    return list(range(a, b+1))

dokumen = {
    "cobaini.pdf": halaman(1, 3),
    "akbarsidiq.pdf": halaman(7, 14),
    "alya.pdf": halaman(15, 22),
}
# dokumen = {
#     "akbarsidiq.pdf": [7,8,9,10,11,12,13,14],
#     "alya.pdf": [15,16,17,18,19,20,21,22],
#     "uja.pdf": [12,13,14],
#     "sdas.pdf": [7,8,9,10,11,12,13,14],
#     "akbsdadarsidiq.pdf": [10,11,12,13,14],
#     "akbadadsrsidiq.pdf": [7,8,9,10,11,12,13,14],
#     "akbarsadasdsidiq.pdf": [7,8,9,10,11,12,13,14],
#     "akbarasdasdsidiq.pdf": [7,8,9,10,11,12,13,14],
#     "akbarasdasdsidiq.pdf": [7,8,9,10,11,12,13,14],

# }

# ==============================
# PROSES SPLIT
# ==============================
for nama_file, pages in dokumen.items():
    writer = PdfWriter()

    for p in pages:
        writer.add_page(reader.pages[p-1])  # -1 karena index mulai dari 0

    output_path = os.path.join(output_folder, nama_file)

    with open(output_path, "wb") as f:
        writer.write(f)

    print(f"Berhasil buat: {nama_file}")
