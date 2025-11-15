from models.musica_models import Musica
from db import db  
import json
from flask import make_response, request

def get_musicas():
    musicas = Musica.query.all() 
    
    if not musicas: 
        response = make_response(
            json.dumps({
                'mensagem': 'Nenhuma música encontrada.',
                'dados': []  
            }, ensure_ascii=False, sort_keys=False)
        )
    else:
        response = make_response(
            json.dumps({
                'mensagem': 'Lista de músicas.',
                'dados': [musica.json() for musica in musicas] 
            }, ensure_ascii=False, sort_keys=False)
        )
    
    response.headers['Content-Type'] = 'application/json'
    return response

def get_musica_by_id(musica_id):
    musica = Musica.query.get(musica_id)

    if musica:  
        response = make_response(
            json.dumps({
                'mensagem': 'Música encontrada.',
                'dados': musica.json() 
            }, ensure_ascii=False, sort_keys=False)
        )
        response.headers['Content-Type'] = 'application/json' 
        return response
    else:
       
        response = make_response(
            json.dumps({'mensagem': 'Música não encontrada.', 'dados': {}}, ensure_ascii=False),
            404  
        )
        response.headers['Content-Type'] = 'application/json' 
        return response
    

def get_musica_by_nome(musica_nome):
    musica = Musica.query.filter_by(nome=musica_nome).first()  

    if musica:
        response = make_response(
            json.dumps({
                'mensagem': 'Música encontrada.',
                'dados': musica.json()
            }, sort_keys=False)
        )
        response.headers['Content-Type'] = 'application/json'
        return response
    else:
        response = make_response(
            json.dumps({
                'mensagem': 'Música não encontrada.',
                'dados': {}
            }, sort_keys=False)
        )
        response.headers['Content-Type'] = 'application/json'
        return response, 404



def create_musica(musica_data):

    if not all(key in musica_data for key in ['nome', 'artista', 'album', 'lancamento']):
        response = make_response(
            json.dumps({'mensagem': 'Dados inválidos. Nome, artista, álbum e lançamento são obrigatórios.'}, ensure_ascii=False),
            400  
        )
        response.headers['Content-Type'] = 'application/json'  
        return response
    
   
    novo_musica = Musica(
        nome=musica_data['nome'],
        artista=musica_data['artista'],
        album=musica_data['album'],
        lancamento=musica_data['lancamento']
    )
    
    db.session.add(novo_musica)
    db.session.commit() 

 
    response = make_response(
        json.dumps({
            'mensagem': 'Música cadastrada com sucesso.',
            'musica': novo_musica.json() 
        }, ensure_ascii=False, sort_keys=False)
    )
    response.headers['Content-Type'] = 'application/json' 
    return response


def update_musica(musica_id, musica_data):
    musica = Musica.query.get(musica_id) 

    if not musica: 
        response = make_response(
            json.dumps({'mensagem': 'Música não encontrada.'}, ensure_ascii=False),
            404  
        )
        response.headers['Content-Type'] = 'application/json'  
        return response

 
    if not all(key in musica_data for key in ['nome', 'artista', 'album', 'lancamento']):
        response = make_response(
            json.dumps({'mensagem': 'Dados inválidos. Nome, artista, álbum e lançamento são obrigatórios.'}, ensure_ascii=False),
            400  
        )
        response.headers['Content-Type'] = 'application/json'  
        return response

    musica.nome=musica_data['nome']
    musica.artista=musica_data['artista']
    musica.album=musica_data['album']
    musica.lancamento=musica_data['lancamento']

    db.session.commit() 


    response = make_response(
        json.dumps({
            'mensagem': 'Música atualizada com sucesso.',
            'musica': musica.json()
        }, ensure_ascii=False, sort_keys=False)
    )
    response.headers['Content-Type'] = 'application/json'  
    return response



def delete_musica(musica_id):
    confirmacao = request.args.get('confirmacao')  

    if confirmacao != 'true':  
        response = make_response(
            json.dumps({'mensagem': 'Confirmação necessária para excluir a música.'}, ensure_ascii=False),
            400  
        )
        response.headers['Content-Type'] = 'application/json'
        return response

    musica = Musica.query.get(musica_id) 
    if not musica:  
        response = make_response(
            json.dumps({'mensagem': 'Música não encontrada.'}, ensure_ascii=False),
            404 
        )
        response.headers['Content-Type'] = 'application/json'
        return response

    db.session.delete(musica)
    db.session.commit() 


    response = make_response(
        json.dumps({'mensagem': 'Música excluída com sucesso.'}, ensure_ascii=False, sort_keys=False)
    )
    response.headers['Content-Type'] = 'application/json'
    return response
