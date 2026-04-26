from flask import Flask, render_template, request, send_file
from encryption import encrypt_file, decrypt_file, generate_key
import os

app = Flask(__name__)

KEY = generate_key()

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        file = request.files["file"]
        action = request.form["action"]

        file_data = file.read()

        if action == "encrypt":
            result = encrypt_file(file_data, KEY)
            filename = "encrypted.bin"
        else:
            result = decrypt_file(file_data, KEY)
            filename = "decrypted.txt"

        with open(filename, "wb") as f:
            f.write(result)

        return send_file(filename, as_attachment=True)

    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)S