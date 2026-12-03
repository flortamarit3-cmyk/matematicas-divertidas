
from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def inicio():

    resultado = None
    error = None

    if request.method == "POST":

        numero1 = request.form.get("numero1")
        numero2 = request.form.get("numero2")
        operacion = request.form.get("operacion")

        try:
            n1 = float(numero1)
            n2 = float(numero2)

            if operacion == "suma":
                resultado = n1 + n2

            elif operacion == "resta":
                resultado = n1 - n2

            elif operacion == "multiplicacion":
                resultado = n1 * n2

            elif operacion == "division":
                if n2 == 0:
                    error = "No se puede dividir entre cero"
                else:
                    resultado = n1 / n2

        except ValueError:
            error = "Debes introducir números válidos"

    return render_template(
        "index.html",
        resultado=resultado,
        error=error
    )


if __name__ == "__main__":
    app.run(debug=True)

