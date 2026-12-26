from siteportfoliotres import database
from datetime import datetime
from zoneinfo import ZoneInfo



class EmailBancoDados(database.Model) :
    id = database.Column(database.Integer, primary_key=True)
    username = database.Column(database.String, nullable=False)
    email = database.Column(database.String, nullable=False)
    telefone = database.Column(database.String,nullable= False)
    suamensagem = database.Column(database.Text,nullable =False)
    data_envio = database.Column(
    database.DateTime,
    default=lambda: datetime.now(
        ZoneInfo("America/Sao_Paulo")
    ).replace(tzinfo=None)
)