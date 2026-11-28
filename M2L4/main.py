
from flask import Flask, render_template, request
import os

# Mostra o caminho exato onde o Flask vai procurar o HTML
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PASTA_HTML = os.path.join(BASE_DIR, "templates")

app = Flask(
    __name__,
    template_folder=PASTA_HTML
)

@app.route("/", methods=["GET", "POST"])
def inicio():
    resultado = None
    mensagem = None
    nome = None

    if request.method == "POST":
        nome = request.form.get("nome")

        resultado = 10

        mensagem = "Você parece ser uma pessoa incrível! 😎"

    return render_template(
        "index.html",
        resultado=resultado,
        mensagem=mensagem,
        nome=nome
    )

if __name__ == "__main__":
    print("Pasta do projeto:", BASE_DIR)
    print("Pasta dos HTML:", PASTA_HTML)
    print("Arquivos encontrados:", os.listdir(PASTA_HTML)
          if os.path.exists(PASTA_HTML) else "PASTA NÃO EXISTE")

    app.run(debug=True)
