from flask import Flask, render_template, request, redirect
import pandas as pd
import os

app = Flask(__name__)
ARQUIVO = "respostas.xlsx"

@app.route("/", methods=["GET", "POST"])
def formulario():
    if request.method == "POST":
        dados = {
            "Nome": request.form["nome"],
            "Série": request.form["serie"],
            "Eloize": request.form["eloize"],
            "Diego": request.form["diego"],
            "Graziane": request.form["graziane"],
            "Jeanete": request.form["jeanete"],
            "Jéssica": request.form["jessica"],
            "Priscila": request.form["priscila"],
            "Rodrigo": request.form["rodrigo"]
        }

        df_novo = pd.DataFrame([dados])

        if os.path.exists(ARQUIVO):
            df_antigo = pd.read_excel(ARQUIVO)
            df_novo = pd.concat([df_antigo, df_novo], ignore_index=True)

        df_novo.to_excel(ARQUIVO, index=False)
        return redirect("/")

    return render_template("form.html")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
