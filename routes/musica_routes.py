from flask import Blueprint, request 
from controllers.musica_controllers import (
    get_musicas,
    get_musica_by_id,
    get_musica_by_nome,
    create_musica,
    update_musica,
    delete_musica
)

musica_routes = Blueprint('musica_routes', __name__)  

@musica_routes.route('/Musica', methods=['GET'])
def musicas_get():
    return get_musicas()

@musica_routes.route('/Musica/<int:musica_id>', methods=['GET'])
def musica_get_by_id(musica_id):
    return get_musica_by_id(musica_id)

@musica_routes.route('/Musica/<string:musica_nome>', methods=['GET'])
def musica_get_by_nome(musica_nome):
    return get_musica_by_nome(musica_nome)

@musica_routes.route('/Musica', methods=['POST'])
def musicas_post():
    return create_musica(request.json)

@musica_routes.route('/Musica/<int:musica_id>', methods=['PUT'])
def musicas_put(musica_id):
    return update_musica(musica_id, request.json)

@musica_routes.route('/Musica/<int:musica_id>', methods=['DELETE'])
def musica_delete(musica_id):
    return delete_musica(musica_id)
