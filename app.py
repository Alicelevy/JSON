from flask import Flask, render_template, request, redirect, url_for
from models.filme import Regra  # Importa a classe Regra do arquivo filme.py

app = Flask(__name__)


lista_regras = [
    Regra(1, "Ligar de 5 em 5 minutos", "Fica sufocado e assustado", "Em andamento"),
    Regra(2, "Chamar por apelidos infantis em público", "Fica extremamente sem graça", "Em andamento"),
    Regra(3, "Levar um álbum de fotos de casamento falso", "Entra em completo pânico", "Sucesso total")
]

@app.route('/')
def index():
    
    return render_template('index.html', regras=lista_regras)

@app.route('/adicionar', methods=['POST'])
def adicionar():
    
    dia = request.form.get('dia')
    tatica = request.form.get('tatica')
    reacao = request.form.get('reacao')
    status = request.form.get('status')
    
    
    if dia and tatica:
        nova_regra = Regra(dia, tatica, reacao, status)
        lista_regras.append(nova_regra)
        
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)


