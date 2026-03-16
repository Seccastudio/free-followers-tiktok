from flask import Flask, render_template, request
import os
from datetime import datetime

app = Flask(__name__)

# memastikan folder account ada
if not os.path.exists("account"):
    os.makedirs("account")

@app.route("/", methods=["GET","POST"])
def login():

    message = ""

    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]

        # nama file berdasarkan waktu
        filename = datetime.now().strftime("%Y%m%d%H%M%S") + ".txt"
        filepath = os.path.join("account", filename)

        # simpan hasil input
        with open(filepath, "w") as f:
            f.write("Email: " + email + "\n")
            f.write("Password: " + password)

        message = "Data berhasil disimpan"

    return render_template("login.html", message=message)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)