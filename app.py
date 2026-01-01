from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    nama = ""
    nim = ""

    if request.method == "POST":
        nama = request.form["nama"]
        nim = request.form["nim"]

    return render_template("index.html", nama=nama, nim=nim)

if __name__ == "__main__":
    app.run(debug=True)
