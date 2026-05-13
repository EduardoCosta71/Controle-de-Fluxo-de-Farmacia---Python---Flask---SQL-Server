
from flask import Flask, render_template, request, redirect, url_for, session
from flask.cli import load_dotenv
import pyodbc #biblioteca para conexao com o SQL SERVER
from werkzeug.security import generate_password_hash, check_password_hash #biblioteca para hash de senha (opcional, mas recomendado para segurança)
import re 
import dotenv
import os

load_dotenv()


#Criação da aplicacao Flask
app = Flask(__name__)


def get_db_connection():
    #Função para estabelecer conexão com o banco de dados SQL Server
    return pyodbc.connect(
        'DRIVER={SQL Server};'
        'SERVER=localhost\\SQLEXPRESS;'  # Substitua pelo nome do seu servidor e instância
        'DATABASE=CadastroLogin;'  # Substitua pelo nome do seu banco de dados
        'Trusted_Connection=yes;'
    )
#Função para validar o formato do email usando expressões regulares
def validate_email(email):
    #Função para validar o formato do email usando expressões regulares
    padrão = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(padrão, email) is not None

#Função para validar a senha (mínimo 8 caracteres, pelo menos uma letra maiúscula, uma letra minúscula e um número)
def validate_password(password):
    #Função para validar a senha (mínimo 8 caracteres, pelo menos uma letra maiúscula, uma letra minúscula e um número)
    if len(password) < 8:
        return False
    if not re.search(r'[A-Z]', password):
        return False
    if not re.search(r'[a-z]', password):
        return False
    if not re.search(r'[0-9]', password):
        return False
    return True

#Função para verificar se o email já está registrado no banco de dados
def email_exists(email):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM USUARIOS WHERE EMAIL_USUARIOS = ?', (email,))
    usuario = cursor.fetchone()
    conn.close()
    return usuario is not None


#Rota para a página de login
@app.route('/')
def index():
    
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    #Conectar com o banco de dados e buscar os usuários
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute('SELECT * FROM USUARIOS')
    usuarios = cursor.fetchall()

    conn.close()

    return render_template('dashboard.html', usuarios=usuarios)

#Rota para a página de cadastro
@app.route('/cadastro', methods=['GET', 'POST'])
def cadastro():
    #Verificar se o método da requisição é POST (quando o formulário de cadastro é enviado)
    if request.method == 'POST':
        #Obter os dados do formulário de cadastro
        nome = request.form['nome']
        email = request.form['email']
        senha = request.form['senha']
        telefone = request.form['telefone']
        genero = request.form['genero']
        cpf = request.form['cpf']

#Validar o email e a senha usando as funções de validação
        if not validate_email(email):
            return 'Email inválido. Tente novamente.'
        
        if not validate_password(senha):
            return 'Senha inválida. A senha deve conter pelo menos 8 caracteres, incluindo uma letra maiúscula, uma letra minúscula e um número. Tente novamente.'
        
        senha_hash = generate_password_hash(senha)  # Gerar o hash da senha para armazenamento seguro


        #Conectar com o banco de dados e inserir o novo usuário
        conn = get_db_connection()
        cursor = conn.cursor()

        cursor.execute('INSERT INTO USUARIOS (NOME_USUARIOS, EMAIL_USUARIOS, SENHA_USUARIOS, TEL_USUARIOS, GENERO, CPF) VALUES (?, ?, ?, ?, ?, ?)', (nome, email, senha_hash, telefone, genero, cpf))
        conn.commit()
        conn.close()

        return redirect(url_for('index'))

    return render_template('cadastro.html')


#Verificar as credenciais do usuário durante o login
@app.route('/login', methods=['GET','POST'])
def login():
    #Verificar se o método da requisição é POST (quando o formulário de login é enviado)
    if request.method == 'POST':
        
#Obter os dados do formulário de login
        email = request.form['email']
        senha = request.form['senha']

    #Conectar com o banco de dados e verificar as credenciais do usuário
        conn = get_db_connection()
        cursor = conn.cursor()

        cursor.execute('SELECT * FROM USUARIOS WHERE EMAIL_USUARIOS = ? ', (email,))
        usuario = cursor.fetchone()

        conn.close()
#Se o usuário for encontrado, armazenar o ID do usuário na sessão e redirecionar para a página principal
        if usuario and check_password_hash(usuario[3], senha):  # Verificar a senha usando o hash armazenado
            session['user_id'] = usuario[0]  # Armazena o ID do usuário na sessão
            return redirect(url_for('index'))
        else:
            return 'Credenciais inválidas. Tente novamente.'
    return render_template('login.html')

#Rota para a página de dashboard (apenas acessível para usuários logados)
@app.route('/dashboard')
def dashboard():

    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM USUARIOS')
    usuarios = cursor.fetchall()
    conn.close()

    return render_template('dashboard.html', usuarios=usuarios)

#importação dos arquivos 
from Farmacia import registrar_rotas
from vender_med import rota_venda
from listar_vendas import rota_listar_vendas


registrar_rotas(app)
rota_venda(app)
rota_listar_vendas(app)




if __name__ == '__main__':
    app.run(debug=True)
    