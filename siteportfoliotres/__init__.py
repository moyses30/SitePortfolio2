
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from dotenv import load_dotenv
import os

# Carregar variáveis locais
load_dotenv()

# Criar aplicação Flask
app = Flask(__name__)

# Corrigir pasta instance na Vercel
if os.environ.get("VERCEL"):
    app.instance_path = "/tmp/instance"
    os.makedirs(app.instance_path, exist_ok=True)

# Configurar chave secreta
secret_key = os.environ.get("SECRET_KEY")

if not secret_key:
    raise RuntimeError("SECRET_KEY não configurada")

app.config["SECRET_KEY"] = secret_key

# Configurar banco de dados
database_url = os.environ.get("DATABASE_URL")

if os.environ.get("VERCEL") and not database_url:
    raise RuntimeError("DATABASE_URL não configurada na Vercel")

app.config["SQLALCHEMY_DATABASE_URI"] = (
    database_url or "sqlite:///meubanco.db"
)

app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

# Inicializar SQLAlchemy
database = SQLAlchemy(app)

# Importar modelos
from siteportfoliotres import models

# Importar rotas
from siteportfoliotres import routes