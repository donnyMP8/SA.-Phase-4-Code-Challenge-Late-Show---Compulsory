from flask import Flask, request, jsonify, make_response, render_template
from flask_migrate import Migrate
from flask_cors import CORS
from models import db, Episode, Guest, Appearance

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///app.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.json.compact = False

CORS(app)
migrate = Migrate(app, db)
db.init_app(app)

@app.route('/')
def home():
    return render_template('index.html')

# GET /episodes
@app.route('/episodes', methods=['GET'])
def get_episodes():
    episodes = Episode.query.all()
    episodes_dict = [episode.to_dict(only=('id', 'date', 'number')) for episode in episodes]
    return make_response(jsonify(episodes_dict), 200)

# GET /episodes/:id
@app.route('/episodes/<int:id>', methods=['GET'])
def get_episode_by_id(id):
    episode = Episode.query.filter(Episode.id == id).first()
    
    if episode:
        episode_dict = episode.to_dict(only=('id', 'date', 'number', 'appearances'))
        return make_response(jsonify(episode_dict), 200)
    else:
        return make_response(jsonify({"error": "Episode not found"}), 404)

# DELETE /episodes/:id
@app.route('/episodes/<int:id>', methods=['DELETE'])
def delete_episode(id):
    episode = Episode.query.filter(Episode.id == id).first()
    
    if episode:
        db.session.delete(episode)
        db.session.commit()
        return make_response(jsonify({}), 204)
    else:
        return make_response(jsonify({"error": "Episode not found"}), 404)

# GET /guests
@app.route('/guests', methods=['GET'])
def get_guests():
    guests = Guest.query.all()
    guests_dict = [guest.to_dict(only=('id', 'name', 'occupation')) for guest in guests]
    return make_response(jsonify(guests_dict), 200)

# POST /appearances
@app.route('/appearances', methods=['POST'])
def create_appearance():
    data = request.get_json()
    
    try:
        new_appearance = Appearance(
            rating=data.get('rating'),
            episode_id=data.get('episode_id'),
            guest_id=data.get('guest_id')
        )
        
        db.session.add(new_appearance)
        db.session.commit()
        
        appearance_dict = new_appearance.to_dict(only=(
            'id', 'rating', 'guest_id', 'episode_id', 'episode', 'guest'
        ))
        
        return make_response(jsonify(appearance_dict), 201)
    
    except ValueError as e:
        return make_response(jsonify({"errors": [str(e)]}), 400)
    except Exception as e:
        db.session.rollback()
        return make_response(jsonify({"errors": ["validation errors"]}), 400)

if __name__ == '__main__':
    app.run(port=5555, debug=True)