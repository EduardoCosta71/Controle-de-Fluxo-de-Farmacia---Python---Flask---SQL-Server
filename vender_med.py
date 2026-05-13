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

def rota_venda(app):

    #Rota para vender um medicamento
    @app.route('/vender_med', methods=['GET', 'POST'])
    def vender_med():

        total = None
        nome_medicamento = None
        quantidade_vendida = None

        if request.method == 'POST':

            nome_medicamento = request.form['nome']
            quantidade_vendida = request.form['quantidade_vendida']
            valor = request.form['valor']

            total = float(quantidade_vendida) * float(valor)

            conn = get_db_connection()
            cursor = conn.cursor()

            # Verificar se o medicamento existe e obter a quantidade atual
            cursor.execute('SELECT QUANTIDADE_MEDICAMENTOS FROM Remedios WHERE NOME_MEDICAMENTOS = ?', (nome_medicamento,))
            resultado = cursor.fetchone()

            if resultado:
                quantidade_atual = resultado[0]
                nova_quantidade = quantidade_atual - int(quantidade_vendida)
            

                if nova_quantidade >= 0:
                    # Atualizar a quantidade no banco de dados
                    cursor.execute('UPDATE Remedios SET QUANTIDADE_MEDICAMENTOS = ? WHERE NOME_MEDICAMENTOS = ?',
                                   (nova_quantidade, nome_medicamento))
                    

                    # Inserir a venda na tabela de vendas
                    cursor.execute('INSERT INTO Vendas (NOME_MEDICAMENTO, QUANTIDADE_VENDIDA, VALOR_UNITARIO, VALOR_TOTAL, DATA_VENDA) VALUES (?, ?, ?, ?, GETDATE())',
                                   (nome_medicamento, quantidade_vendida, valor, total))   
                    conn.commit()
                    conn.close()
                    
                    return render_template('vender_med.html', total=total, 
                                           nome=nome_medicamento,
                                             quantidade_vendida=quantidade_vendida,
                                             valor=valor,
                                             mensagem="Venda realizada com sucesso!")
                
                else:
                    conn.close()
                    return "Quantidade insuficiente em estoque."
                
            else:
                conn.close()
                return "Medicamento não encontrado."
        return render_template('vender_med.html', total=total)



   
    
    print('Rotas de venda de medicamento registradas com sucesso!')