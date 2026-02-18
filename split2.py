from flask import Flask, request, send_file
from PyPDF2 import PdfReader, PdfWriter
import os

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def upload():
    if request.method == "POST":
        file = request.files["pdf"]
        reader = PdfReader(file)

        writer = PdfWriter()
        for i in range(3):  # contoh ambil 3 halaman
            writer.add_page(reader.pages[i])

        output = "hasil.pdf"
        with open(output, "wb") as f:
            writer.write(f)

        return send_file(output, as_attachment=True)

    return '''
    <form method="post" enctype="multipart/form-data">
    <input type="file" name="pdf">
    <button>Upload</button>
    </form>
    '''

# app.run(debug=True)
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
