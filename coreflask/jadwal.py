from flask import Flask, render_template, request, redirect, session, send_file
import mysql.connector
from fpdf import FPDF

app = Flask(__name__)
app.secret_key = "secret_ahmad"

def get_db_ahmad():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="db_ahmad_jadwal"
    )

@app.route("/", methods=["GET", "POST"])
def login_ahmad():
    if request.method == "POST":
        if request.form["username_ahmad"] == "admin" and request.form["password_ahmad"] == "admin":
            session["login_ahmad"] = True
            return redirect("/dashboard")
    return render_template("login_ahmad.html")

@app.route("/dashboard")
def dashboard_ahmad():
    if "login_ahmad" not in session:
        return redirect("/")
    return render_template("dashboard_ahmad.html")

@app.route("/jadwal")
def jadwal_ahmad():
    db_ahmad = get_db_ahmad()
    cursor_ahmad = db_ahmad.cursor(dictionary=True)
    cursor_ahmad.execute("SELECT * FROM jadwal")
    data_ahmad = cursor_ahmad.fetchall()
    return render_template("jadwal_ahmad.html", jadwal_ahmad=data_ahmad)

@app.route("/tambah", methods=["GET", "POST"])
def tambah_ahmad():
    if request.method == "POST":
        db_ahmad = get_db_ahmad()
        cursor_ahmad = db_ahmad.cursor()
        cursor_ahmad.execute(
            "INSERT INTO jadwal (hari,jam_awal,jam_akhir,kelas,mapel,guru) VALUES (%s,%s,%s,%s,%s,%s)",
            (
                request.form["hari_ahmad"],
                request.form["jam_awal_ahmad"],
                request.form["jam_akhir_ahmad"],
                request.form["kelas_ahmad"],
                request.form["mapel_ahmad"],
                request.form["guru_ahmad"]
            )
        )
        db_ahmad.commit()
        return redirect("/jadwal")
    return render_template("tambah_ahmad.html")

@app.route("/edit/<id>")
def edit_ahmad(id):
    db_ahmad = get_db_ahmad()
    cursor_ahmad = db_ahmad.cursor(dictionary=True)
    cursor_ahmad.execute("SELECT * FROM jadwal WHERE id=%s", (id,))
    data_ahmad = cursor_ahmad.fetchone()
    return render_template("edit_ahmad.html", data_ahmad=data_ahmad)

@app.route("/update", methods=["POST"])
def update_ahmad():
    db_ahmad = get_db_ahmad()
    cursor_ahmad = db_ahmad.cursor()
    cursor_ahmad.execute(
        """UPDATE jadwal SET hari=%s, jam_awal=%s, jam_akhir=%s,
        kelas=%s, mapel=%s, guru=%s WHERE id=%s""",
        (
            request.form["hari_ahmad"],
            request.form["jam_awal_ahmad"],
            request.form["jam_akhir_ahmad"],
            request.form["kelas_ahmad"],
            request.form["mapel_ahmad"],
            request.form["guru_ahmad"],
            request.form["id_ahmad"]
        )
    )
    db_ahmad.commit()
    return redirect("/jadwal")

@app.route("/hapus/<id>")
def hapus_ahmad(id):
    db_ahmad = get_db_ahmad()
    cursor_ahmad = db_ahmad.cursor()
    cursor_ahmad.execute("DELETE FROM jadwal WHERE id=%s", (id,))
    db_ahmad.commit()
    return redirect("/jadwal")

@app.route("/cetak")
def cetak_ahmad():
    db_ahmad = get_db_ahmad()
    cursor_ahmad = db_ahmad.cursor(dictionary=True)
    cursor_ahmad.execute("SELECT * FROM jadwal")
    data_ahmad = cursor_ahmad.fetchall()

    pdf_ahmad = FPDF()
    pdf_ahmad.add_page()
    pdf_ahmad.set_font("Arial", "B", 14)
    pdf_ahmad.cell(0, 10, "JADWAL PELAJARAN_AHMAD", ln=True, align="C")
    pdf_ahmad.ln(5)

    pdf_ahmad.set_font("Arial", size=10)
    for j in data_ahmad:
        pdf_ahmad.cell(
            0, 8,
            f"{j['hari']} | {j['jam_awal']}-{j['jam_akhir']} | {j['kelas']} | {j['mapel']} | {j['guru']}",
            ln=True
        )

    pdf_ahmad.output("jadwal_ahmad.pdf")
    return send_file("jadwal_ahmad.pdf", as_attachment=True)

@app.route("/logout")
def logout_ahmad():
    session.clear()
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)
