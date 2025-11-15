
from db import db


class Musica(db.Model):
   
    __tablename__ = 'musicas'

    id = db.Column(db.Integer, primary_key=True) 
    nome = db.Column(db.String(100), nullable=False)  
    artista = db.Column(db.String(100), nullable=False) 
    album = db.Column(db.String(100), nullable=False) 
    lancamento = db.Column(db.Float, nullable=False) 


    def json(self):
        return {
            'id': self.id,
            'nome': self.nome,
            'artista': self.artista,
            'album': self.album,
            'lancamento': self.lancamento
        }
