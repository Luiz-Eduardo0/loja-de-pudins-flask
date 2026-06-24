from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)

def conectar_banco():
    conn = sqlite3.connect('loja_pudins.db')
    conn.row_factory = sqlite3.Row
    return conn
    

@app.route('/', methods=['GET'])
def home():
    return render_template('index.html')

@app.route('/fazer-pedido', methods=['POST'])
def fazer_pedido():
    nome = request.form.get('nome_cliente')
    sabor = request.form.get('sabor')
    quantidade = request.form.get('quantidade')

    conn = conectar_banco()
    
    conn.execute('INSERT INTO pedidos(nome_cliente, sabor, quantidade) VALUES (?,?,?)', (nome, sabor, quantidade))

    conn.commit()
    conn.close()
    

    return f"<h1>Sucesso!</h1><p>O pedido de {quantidade} pudim(ns) de {sabor} para {nome} foi anotado.</p><a href='/'>Fazer um novo pedido</a>"

@app.route('/admin', methods=['GET'])
def admin():
    conn = conectar_banco()

    lista_de_pedidos = conn.execute('SELECT * FROM pedidos').fetchall()

    conn.close()
    
    return render_template('admin.html', pedidos=lista_de_pedidos)

if __name__=='__main__':
    app.run(debug=True)