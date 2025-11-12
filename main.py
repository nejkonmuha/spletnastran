from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)

@app.route('/homepage/<ime_podjetja>')
def hello_world(ime_podjetja):
    return render_template("main.html", ime_podjetja=ime_podjetja)

@app.route('/test/')
def test():
    return render_template("form_test.html")

@app.route('/form-submit')
def handle_form():
    uporabnisko_ime = request.args.get("username")
    geslo = request.args.get("password")

    conn = sqlite3.connect("text.db")
    cursor = conn.cursor()

    select_command = 'SELECT * FROM contats WHERE first_name = "' + uporabnisko_ime + '" AND last_name = "' + geslo + '";'
    print(select_command)

    cursor.execute(select_command)
    ls = cursor.fetchall()
    conn.close()

    if len(ls)>0:
        return "Prijava uspešna"
    else:
        return "Uporabniško ime ali geslo ni pravilno"


@app.route('/view_db')
def view_db():
    conn = sqlite3.connect("text.db")
    cursor = conn.cursor()
    cursor.execute("select * from contats;")
    return cursor.fetchall()

@app.route('/registracija/')
def registracija():
    return render_template("registracija.html")

@app.route('/registracija-submit/')
def registracija_submit():
    uporabnisko_ime = request.args.get("username")
    geslo = request.args.get("password")
    
    insert_command ='INSERT INTO contats(first_name, last_name) VALUES("'+uporabnisko_ime+'", "'+geslo+'");'
    print(insert_command)
    conn = sqlite3.connect("text.db")
    cursor = conn.cursor()
    cursor.execute(insert_command)
    conn.commit()
    return "V izdelavi"



app.run(debug=True)