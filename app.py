from flask import Flask, render_template
import random

app = Flask(__name__)

mensagens = [
    "Mulheres são símbolo de força e inspiração.",
    "Feliz Dia das Mulheres! 💜",
    "O mundo é mais forte com mulheres incríveis.",
    "Que nunca falte respeito, igualdade e reconhecimento.",
    "Hoje celebramos a força, coragem e determinação das mulheres."
]

@app.route("/")
def home():
    mensagem = random.choice(mensagens)
    return render_template("index.html", mensagem=mensagem)

if __name__ == "__main__":
    app.run(debug=True)