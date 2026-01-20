from flask import Flask, render_template, request

app = Flask(__name__)

project = [
    {"name":"Un juego con PyGame",
    "descripcion":"Este proyecto es un juego creado en 2D gracias a la biblioteca PyGame",
    "link":"link1.com"},
    {"name":"Bot de Discord",
    "descripcion":"Este proyecto es un bot que responde a distintos comandos creado gracias a la biblioteca Discord",
    "link":"link1.com"}
]

@app.route("/")
def index():
    return render_template("index.html", project=project)

@app.route("/contact", methods = ["POST"])
def contact():
    name = request.form["name"]
    message = request.form["message"]

    print(name, message)

    return "Mensaje enviado"

if __name__ == "__main__":
    app.run(debug=True)
