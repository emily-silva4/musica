from flask import Flask 
from db import db 
from routes.musica_routes import musica_routes  

app = Flask(__name__)  


app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///musicas.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app) 

app.register_blueprint(musica_routes)

if __name__ == '__main__':
  
    with app.app_context():
        db.create_all()
    
    app.run(debug=True)
