from flask import Flask, render_template, request
import requests

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/buscarcep', methods=['POST'])
def buscarcep():
    cep = request.form['cep']

    url = f'https://viacep.com.br/ws/{cep}/json/'

    resposta = requests.get(url)
    dados = resposta.json()

    return render_template('index.html', endereco=dados)

if __name__ == '__main__':
    app.run(debug=True)