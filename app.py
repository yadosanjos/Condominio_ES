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
    Unidade = repo.Listar_Unidades()
    return render_template('Assembleia_Detalhe.html', Assembleia = Assembleia, Pauta = Pauta, Unidade = Unidade)


@app.route('/Assembleia/<int:Assembleia_id>/Checkin', methods=['POST'])
def Checkin_Assembleia(Assembleia_id):
    Unidade_id = request.form.get('Unidade_id')
    Morador_id = request.form.get('Morador_id', 1)

    if Unidade_id:
        repo.Registrar_Checkin(Assembleia_id, int(Morador_id), int(Unidade_id))
        flash('Checkin realizado com sucesso!', 'success')
        
    return redirect(url_for('Detalhe_Assembleia', Assembleia_id = Assembleia_id))


@app.route('/Pauta/<int:Pauta_id>/Votar', methods=['POST'])
def Votar_Pauta(Pauta_id):
    Assembleia_id = request.form.get('Assembleia_id')
    Unidade_id = request.form.get('Unidade_id')
    opcao = request.form.get('opcao')
    Morador_id = request.form.get('Morador_id', 1)

    if opcao and Unidade_id:
        Unidade = repo.Listar_Unidades()
        Unidade = next((u for u in Unidade if u.id == int(Unidade_id)), None)
        peso = Unidade.fracao_ideal if Unidade else 1.0

        repo.Registrar_Voto(Pauta_id, int(Unidade_id), int(Morador_id), opcao, peso)
        flash('Voto registrado com sucesso!', 'success')
        
    return redirect(url_for('Detalhe_Assembleia', Assembleia_id = Assembleia_id))




if __name__ == '__main__':
    print("Iniciando servidor Flask")
    app.run(debug=True, port=5000)