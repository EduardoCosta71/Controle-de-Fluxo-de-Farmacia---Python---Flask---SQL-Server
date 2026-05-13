from flask import Flask, render_template, request, redirect, url_for 
from flask import Flask, render_template, request, redirect, url_for, session
import pyodbc #biblioteca para conexao com o SQL SERVER

def get_db_connection():
    #Função para estabelecer conexão com o banco de dados SQL Server
    return pyodbc.connect(
        'DRIVER={SQL Server};'
        'SERVER=localhost\\SQLEXPRESS;'  # Substitua pelo nome do seu servidor e instância
        'DATABASE=CadastroLogin;'  # Substitua pelo nome do seu banco de dados
        'Trusted_Connection=yes;'
    )

def registrar_rotas(app):


    #Rota para cadastrar um novo medicamento
    @app.route('/cadastrar_medicamento', methods=['GET', 'POST'])
    def cadastrar_medicamento():
        if request.method == 'POST':
        
            nome = request.form['nome']
            descricao = request.form['descricao']
            preco = request.form['preco']
            quantidade = request.form['quantidade']
            validade = request.form['validade']
            conn = get_db_connection()
            cursor = conn.cursor()

            cursor.execute('INSERT INTO Remedios (NOME_MEDICAMENTOS, DESCRICAO_MEDICAMENTOS, PRECO_MEDICAMENTOS, QUANTIDADE_MEDICAMENTOS, VALIDADE_MEDICAMENTOS) VALUES (?, ?, ?, ?, ?)',
                       (nome, descricao, preco, quantidade, validade))
        
            conn.commit()
            conn.close()
            return redirect(url_for('dashboard'))
        return render_template('cadastrar_medicamento.html')

    #Rota para listar os medicamentos cadastrados
    @app.route('/listar_medicamentos')
    def listar_medicamentos():
        conn = get_db_connection()
        cursor = conn.cursor()

        cursor.execute('SELECT * FROM Remedios')
        remedios = cursor.fetchall()
        print('foi')
        

        conn.close()
        return render_template('listar_medicamentos.html', remedios=remedios)

#Rota para consultar um medicamento específico
    @app.route('/consultar_medicamento/<int:id>')
    def consultar_medicamento(id):
        conn = get_db_connection()
        cursor = conn.cursor()

        cursor.execute('SELECT * FROM Remedios WHERE ID_MEDICAMENTOS = ?', (id,))
        remedio = cursor.fetchone()

        conn.close()
        return render_template('dashboard.html', remedio=remedio)

# #Rota para atualizar um medicamento
    @app.route('/atualizar_medicamento/<int:id>', methods=['GET', 'POST'])
    def atualizar_medicamento(id):
        conn = get_db_connection()
        cursor = conn.cursor()

        if request.method == 'POST':
            nome = request.form['nome']
            descricao = request.form['descricao']
            preco = request.form['preco']
            quantidade = request.form['quantidade']
            validade = request.form['validade']

            cursor.execute('UPDATE Remedios SET NOME_MEDICAMENTOS = ?, DESCRICAO_MEDICAMENTOS = ?, PRECO_MEDICAMENTOS = ?, QUANTIDADE_MEDICAMENTOS = ?, VALIDADE_MEDICAMENTOS = ? WHERE ID_MEDICAMENTOS = ?',
                            (nome, descricao, preco, quantidade, validade, id))
        
            conn.commit()
            conn.close()
            return redirect(url_for('listar_medicamentos'))
    
        cursor.execute('SELECT * FROM Remedios WHERE ID_MEDICAMENTOS = ?', (id,))
        remedio = cursor.fetchone()

        conn.close()
        return render_template('editar_medicamentos.html', remedio=remedio)


  #Rota para excluir um medicamento
    @app.route('/excluir_medicamento/<int:id>')
    def excluir_medicamento(id):
        
        conn = get_db_connection()
        cursor = conn.cursor()

        cursor.execute('DELETE FROM Remedios WHERE ID_MEDICAMENTOS = ?', (id,))
    
        conn.commit()
        conn.close()
        return redirect(url_for('listar_medicamentos'))




    print("Farmacia.py carregado com sucesso!")