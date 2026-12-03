from flask import Flask, render_template, request, redirect, url_for, flash
import Gestao_Condominio.Repositorio_MySQL as repo

app = Flask(__name__)
app.secret_key = 'chave_secreta_condominio'

@app.route('/')
def index():
    Assembleia = repo.Listar_Assembleias()
    Unidade = repo.Listar_Unidades()
    return render_template('index.html', Assembleia = Assembleia, Unidade = Unidade)


@app.route('/Assembleia/<int:Assembleia_id>')
def Detalhe_Assembleia(Assembleia_id):
    Assembleia = repo.Assembleia_por_id(Assembleia_id)
    if not Assembleia:
        return "Assembleia não encontrada", 404

    Pauta = repo.Pautas_por_Assembleia(Assembleia_id)
    return render_template('Assembleia_Detalhe.html', Assembleia = Assembleia, Pauta = Pauta)


if __name__ == '__main__':
    print("Iniciando servidor Flask")
    app.run(debug=True, port=5000)