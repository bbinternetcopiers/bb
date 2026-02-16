from flask import Flask, render_template, request, send_file
import subprocess, os, uuid

app = Flask(__name__)

UPLOAD = "uploads"
OUTPUT = "outputs"
os.makedirs(UPLOAD, exist_ok=True)
os.makedirs(OUTPUT, exist_ok=True)

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        file = request.files["pdf"]
        in_file = f"{UPLOAD}/{uuid.uuid4()}.pdf"
        out_file = f"{OUTPUT}/{uuid.uuid4()}.pdf"

        file.save(in_file)

        subprocess.run([
            "gs",
            "-sDEVICE=pdfwrite",
            "-dCompatibilityLevel=1.4",
            "-dPDFSETTINGS=/screen",
            "-dNOPAUSE",
            "-dQUIET",
            "-dBATCH",
            f"-sOutputFile={out_file}",
            in_file
        ])

        return send_file(out_file, as_attachment=True)

    return render_template("index.html")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
