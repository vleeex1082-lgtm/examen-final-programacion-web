from flask import Flask, render_template, request

app = Flask(__name__)

PRECIO_TARRO = 9000

# Usuarios registrados con su contraseña y tipo
usuarios = {
    "juan": {"clave": "admin", "tipo": "administrador"},
    "pepe": {"clave": "user", "tipo": "usuario"},
}


def obtener_porcentaje(edad):
    if 18 <= edad <= 30:
        return 15
    if edad > 30:
        return 25
    return 0


def calcular_compra(edad, cantidad):
    total = cantidad * PRECIO_TARRO
    descuento = total * obtener_porcentaje(edad) // 100
    return total, descuento, total - descuento


def verificar_usuario(nombre, clave):
    return nombre in usuarios and usuarios[nombre]["clave"] == clave


@app.route("/")
def inicio():
    return render_template("index.html")


@app.route("/ejercicio1", methods=["GET", "POST"])
def ejercicio1():
    nombre = ""
    edad = ""
    cantidad = ""
    resultado = None
    error = None

    if request.method == "POST":
        nombre = request.form.get("nombre", "").strip()
        edad = request.form.get("edad", "").strip()
        cantidad = request.form.get("cantidad", "").strip()

        try:
            numero_edad = int(edad)
            numero_cantidad = int(cantidad)
        except ValueError:
            error = "La edad y la cantidad deben ser números enteros."
        else:
            if nombre == "":
                error = "Debes ingresar tu nombre."
            elif numero_edad < 0 or numero_edad > 120:
                error = "La edad debe estar entre 0 y 120."
            elif numero_cantidad < 1:
                error = "La cantidad de tarros debe ser 1 o más."
            else:
                total, descuento, total_pagar = calcular_compra(numero_edad, numero_cantidad)
                resultado = {
                    "nombre": nombre,
                    "total": total,
                    "descuento": descuento,
                    "total_pagar": total_pagar,
                }

    return render_template(
        "ejercicio1.html",
        nombre=nombre,
        edad=edad,
        cantidad=cantidad,
        resultado=resultado,
        error=error,
    )


@app.route("/ejercicio2", methods=["GET", "POST"])
def ejercicio2():
    nombre = ""
    mensaje = None
    correcto = False

    if request.method == "POST":
        nombre = request.form.get("nombre", "").strip()
        clave = request.form.get("clave", "")

        if verificar_usuario(nombre, clave):
            correcto = True
            mensaje = "Bienvenido " + usuarios[nombre]["tipo"] + " " + nombre
        else:
            mensaje = "Usuario o contraseña incorrectos"

    return render_template("ejercicio2.html", nombre=nombre, mensaje=mensaje, correcto=correcto)


if __name__ == "__main__":
    app.run(debug=True)
