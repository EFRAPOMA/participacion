from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "clave_secreta"

# Diccionario de usuarios en memoria
usuarios = {}

@app.route("/")
def home():
    if "usuario" in session:
        return redirect(url_for("inicio"))
    return redirect(url_for("login"))

@app.route("/registro", methods=["GET", "POST"])
def registro():
    if request.method == "POST":
        usuario = request.form["usuario"]
        contrasena = request.form["contrasena"]
        color = request.form["color"]

        if usuario in usuarios:
            return render_template("registro.html", error="El usuario ya existe.")
        
        usuarios[usuario] = {"contrasena": contrasena, "color": color}
        return redirect(url_for("login"))
    return render_template("registro.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        usuario = request.form["usuario"]
        contrasena = request.form["contrasena"]

        if usuario == "admin" and contrasena == "12345678":
            session["usuario"] = "admin"
            session["color"] = "#87CEEB"  # Azul cielo
            return redirect(url_for("inicio"))

        if usuario in usuarios and usuarios[usuario]["contrasena"] == contrasena:
            session["usuario"] = usuario
            session["color"] = usuarios[usuario]["color"]
            return redirect(url_for("inicio"))

        return render_template("login.html", error="Credenciales inválidas.")
    return render_template("login.html")

@app.route("/inicio")
def inicio():
    if "usuario" not in session:
        return redirect(url_for("login"))
    return render_template("inicio.html", usuario=session["usuario"], color=session["color"])

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))

if __name__ == "__main__":
    app.run(debug=True)
