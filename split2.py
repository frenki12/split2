from flask import Flask, request, send_file
from PyPDF2 import PdfReader, PdfWriter
import os, zipfile, time

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
OUTPUT_FOLDER = "hasil"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

# ==============================
# PARSE HALAMAN (1-3,7,9-10)
# ==============================
def parse_halaman(teks):
    hasil = []

    bagian = teks.split(",")

    for b in bagian:
        b = b.strip()

        if "-" in b:
            a, z = b.split("-")
            hasil.extend(range(int(a), int(z)+1))
        else:
            hasil.append(int(b))

    return hasil

# ==============================
# ROUTE
# ==============================
@app.route("/", methods=["GET", "POST"])
def upload():
    if request.method == "POST":
        file = request.files["pdf"]

        if not file:
            return "Upload file dulu"

        pdf_path = os.path.join(UPLOAD_FOLDER, file.filename)
        file.save(pdf_path)

        reader = PdfReader(pdf_path)

        # ==============================
        # AMBIL INPUT USER
        # ==============================
        # format:
        # nama|1-3
        # akbar|7-14
        # alya|15,16,20
        raw = request.form.get("mapping")

        if not raw:
            return "Isi mapping dulu"

        lines = raw.strip().split("\n")

        hasil_files = []

        for line in lines:
            if "|" not in line:
                continue

            nama, hal = line.split("|")
            nama = nama.strip() + ".pdf"

            pages = parse_halaman(hal)

            writer = PdfWriter()

            for p in pages:
                if p-1 < len(reader.pages):
                    writer.add_page(reader.pages[p-1])

            output_path = os.path.join(OUTPUT_FOLDER, nama)

            with open(output_path, "wb") as f:
                writer.write(f)

            hasil_files.append(output_path)

        # ==============================
        # ZIP HASIL
        # ==============================
        zip_name = f"hasil_{int(time.time())}.zip"
        zip_path = os.path.join(OUTPUT_FOLDER, zip_name)

        with zipfile.ZipFile(zip_path, "w") as zipf:
            for f in hasil_files:
                zipf.write(f, os.path.basename(f))

        return send_file(zip_path, as_attachment=True)

    return '''
    <h2>Upload PDF & Split Manual</h2>

    <form method="post" enctype="multipart/form-data">
        <input type="file" name="pdf" required><br><br>

        <textarea name="mapping" rows="10" cols="50"
        placeholder="Format:
nama|1-3
akbar|7-14
alya|15,16,20
uji|1-3,7,9-10"></textarea><br><br>

        <button>Split</button>
    </form>
    '''

# ==============================
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
