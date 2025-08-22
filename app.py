# Importando o Flask
from flask import Flask
# Importando o PyMySQL
import pymysql
# Importando as rotas
from controllers import routes
# Importando os models
from models.database import db

# Carregando o Flask na variável app
app = Flask(__name__, template_folder='views')

# Chamando as rotas
routes.init_app(app)

# Define o nome do banco de dados
DB_NAME = 'livraria'

# Configura o Flask com o banco definido
app.config['DATABASE_NAME'] = DB_NAME
app.config['SQLALCHEMY_DATABASE_URI'] = f'mysql://root@localhost/{DB_NAME}'

# Inicializa o banco
db.init_app(app=app)

if __name__ == '__main__':
    connection = pymysql.connect(
        host='localhost',
        user='root',
        password='',
        charset='utf8mb4',
        cursorclass=pymysql.cursors.DictCursor
    )
    try:
        with connection.cursor() as cursor:
            cursor.execute(f"CREATE DATABASE IF NOT EXISTS {DB_NAME}")
            print(f"O banco de dados {DB_NAME} está criado!")
    except Exception as e:
        print(f"Erro ao criar o banco de dados: {e}")
    finally:
        connection.close()

    # Cria as tabelas a partir dos models
    with app.test_request_context():
        db.create_all()

    # Roda o servidor
    app.run(host='localhost', port=5000, debug=True)
