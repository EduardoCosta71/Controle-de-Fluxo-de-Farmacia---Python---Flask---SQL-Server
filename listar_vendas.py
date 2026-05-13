from flask import Flask, render_template, request, redirect, url_for 
from flask import Flask, render_template, request, redirect, url_for, session
import pyodbc #biblioteca para conexao com o SQL SERVER

 
#Função para estabelecer conexão com o banco de dados SQL Server
def get_db_connection():
    return pyodbc.connect(
        'DRIVER={SQL Server};'
        'SERVER=localhost\\SQLEXPRESS;'  # Substitua pelo nome do seu servidor e instância
        'DATABASE=CadastroLogin;'  # Substitua pelo nome do seu banco de dados
        'Trusted_Connection=yes;'
    )

def rota_listar_vendas(app):

    #Rota para listar as vendas realizadas
    @app.route('/listar_vendas')
    def listar_vendas():

        conn = get_db_connection()
        cursor = conn.cursor()

        # Consultar as vendas realizadas
        cursor.execute('SELECT NOME_MEDICAMENTO, QUANTIDADE_VENDIDA, VALOR_UNITARIO, VALOR_TOTAL, DATA_VENDA FROM Vendas')
        vendas = cursor.fetchall()

        conn.close()

        return render_template('listar_vendas.html', vendas=vendas)