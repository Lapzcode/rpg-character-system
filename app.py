from flask import Flask, render_template, jsonify, request, session
import os

from database.database import init_db
from database import personagens
from database import formas

app = Flask(__name__)
app.secret_key = "minha_senha_e_secreta"

# --------- TESTES  ---------

# teste = True

# if teste:

# else:

# --------- BANCO DE DADOS  --------- 

init_db()

# --------- ROTAS ---------

@app.route("/")
def home():

	personagem_id = 1 #temporário

	dados = personagens.carregar_personagem(personagem_id)

	return render_template("index.html", dados=dados)

@app.route("/salvar", methods=["POST"])
def salvar():
	
	dados = request.get_json()

	personagem_id = 1 # SUBSTITUIR POR SISTEMA DE LOGIN
	forma_id = int(dados["forma"])

	vida_percentual = dados["vida_percentual"]

	personagens.atualizar_vida(personagem_id, vida_percentual)
	formas.trocar_forma(personagem_id, forma_id)

	return jsonify({"status": "ok"})

# --------- DEBUG ---------

if __name__ == "__main__":
	personagens.criar_testes() #NÃO ESQUECER DE REMOVER DEPOIS
	app.run(debug=True)