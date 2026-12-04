from flask import Flask, render_template, request, redirect, url_for, flash
import Gestao_Condominio.Repositorio_MySQL as repo
from Gestao_Condominio.Estrategias import PesoPorFracaoIdeal, PesoPorUnidade

app = Flask(__name__)
app.secret_key = 'chave_secreta_condominio'

@app.route('/')
def index():
    Assembleia = repo.Listar_Assembleias()
    Unidade = repo.Listar_Unidades()

    Apuracao_Dashboard = {}
    if Assembleia:
        for a in Assembleia:
           aid = a['id'] if isinstance(a, dict) else a.id
           pautas = repo.Pautas_por_Assembleia(aid) 
           Apuracao_Dashboard[aid] = []
           if pautas:
               for p in pautas:
                   pid = p['id'] if isinstance(p, dict) else p.id
                   titulo_pauta = p['titulo'] if isinstance(p, dict) else p.titulo
                   totais, total_peso = repo.Apurar_Votos_Pauta(pid)

                   dados_pauta = { 'pauta_id': pid, 'titulo': titulo_pauta, 'total_peso': total_peso }
                   dados_pauta.update(totais)
                   Apuracao_Dashboard[aid].append(dados_pauta)

    return render_template('index.html', Assembleia = Assembleia, Unidade = Unidade, Apuracao_Dashboard = Apuracao_Dashboard)


@app.route('/Assembleia/<int:Assembleia_id>')
def Detalhe_Assembleia(Assembleia_id):
    Assembleia = repo.Assembleia_por_id(Assembleia_id)
    if not Assembleia:
        return "Assembleia não encontrada", 404

    Pauta = repo.Pautas_por_Assembleia(Assembleia_id)
    Unidade = repo.Listar_Unidades()

    Apuracao = {}
    if Pauta:
        for p in Pauta:
               pid = p['id'] if isinstance(p, dict) else p.id
               totais, _ = repo.Apurar_Votos_Pauta(pid) 
               Apuracao[pid] = totais


    return render_template('Assembleia_Detalhe.html', Assembleia = Assembleia, Pauta = Pauta, Unidade = Unidade, Apuracao = Apuracao)


@app.route('/Assembleia/<int:Assembleia_id>/Checkin', methods=['POST'])
def Checkin_Assembleia(Assembleia_id):
    Unidade_id = request.form.get('Unidade_id')
    Morador_id = request.form.get('Morador_id', 1)

    if Unidade_id:
        sucesso = repo.Registrar_Checkin(Assembleia_id, int(Morador_id), int(Unidade_id))
        if sucesso: 
            flash('Checkin realizado com sucesso!', 'success')
        else:
            flash('Atenção: Check-in já realizado anteriormente para esta assembleia!', 'warning')
        
    return redirect(url_for('Detalhe_Assembleia', Assembleia_id = Assembleia_id))


@app.route('/Pauta/<int:Pauta_id>/Votar', methods=['POST'])
def Votar_Pauta(Pauta_id):
    Assembleia_id = request.form.get('Assembleia_id')
    Unidade_id = request.form.get('Unidade_id')
    opcao = request.form.get('opcao')
    Morador_id = request.form.get('Morador_id', 1)

    if opcao and Unidade_id:
        lista_unidades = repo.Listar_Unidades()

        unidade_encontrada = None
        for u in lista_unidades:
            uid = u['id'] if isinstance(u, dict) else u.id 
            if uid == int(Unidade_id): 
                unidade_encontrada = u 
                break

        estrategia_peso = PesoPorFracaoIdeal()

        if unidade_encontrada: 
            fracao = unidade_encontrada['fracao_ideal'] if isinstance(unidade_encontrada, dict) else unidade_encontrada.fracao_ideal
            peso = estrategia_peso.calcular(fracao)
            print(f"-->; [STRATEGY APORTADA] Regra: {estrategia_peso.descricao()} | Peso atribuído ao voto: {peso}")
        else: 
            peso = 1.0

        sucesso = repo.Registrar_Voto(Pauta_id, int(Unidade_id), int(Morador_id), opcao, peso)
        if sucesso:
            flash('Voto registrado com sucesso!', 'success')
        else:
            flash('Atenção: Esta unidade já votou nesta pauta!', 'warning')
        
    return redirect(url_for('Detalhe_Assembleia', Assembleia_id = Assembleia_id))


@app.route('/Sindico')
def Area_Sindico():
    Assembleia = repo.Listar_Assembleias()
    return render_template('Sindico.html', Assembleia=Assembleia)


@app.route('/Assembleia/Criar', methods=['POST'])
def Criar_Assembleia():
    titulo = request.form.get('titulo')
    data_hora = request.form.get('data_hora')
    link_reuniao = request.form.get('link_reuniao', '')
    antecedencia = request.form.get('antecedencia_checkin_min', 15)
    duracao = request.form.get('duracao_prevista_min', 60)

    if titulo and data_hora:
        try:
            antecedencia = int(antecedencia)
        except (ValueError, TypeError):
            antecedencia = 15

        try:
            duracao = int(duracao)
        except (ValueError, TypeError):
            duracao = 60

        repo.Criar_Assembleia(titulo, data_hora, link_reuniao, antecedencia, duracao)
        
    return redirect(url_for('Area_Sindico'))


@app.route('/Pauta/Criar', methods=['POST'])
def Criar_Pauta():
    Assembleia_id = request.form.get('Assembleia_id')
    titulo = request.form.get('titulo')
    descricao = request.form.get('descricao')

    if Assembleia_id and titulo:
        repo.Criar_Pauta(int(Assembleia_id), titulo, descricao)
        
    return redirect(url_for('Area_Sindico'))



if __name__ == '__main__':
    print("Iniciando servidor Flask")
    app.run(debug=True, port=5000)