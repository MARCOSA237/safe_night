from flask import Flask, request, jsonify, render_template, send_from_directory
from flask_cors import CORS
from datetime import datetime, timedelta
from functools import wraps # Importé
import jwt
import bcrypt
import os # Importé
import random # Importé
from jinja2 import exceptions # Importé

# --- MOCKUP de la Base de Données (Ajouté pour éviter l'erreur d'importation) ---
# REMARQUE : Si vous avez un fichier 'database.py', supprimez ce bloc.
class Database:
    def get_user_by_email(self, email): 
        # Simule l'absence d'utilisateur pour permettre l'enregistrement
        return None
    def create_user(self, data): return 99
    def create_agent(self, data): pass
    def get_available_agents(self): 
        # Simule des données pour la route /api/agents/nearby
        return [{'id': 1, 'name': 'Agent A'}, {'id': 2, 'name': 'Agent B'}]
    def get_agent_by_id(self, agent_id): return {'id': agent_id, 'name': 'Agent X'}
    def create_booking(self, data): return 101

# --- Configuration et Initialisation ---

# Détermine le chemin absolu du répertoire parent (racine du projet 'safenight')
parent_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), os.pardir))
# Chemin absolu vers le dossier frontend (où se trouvent les HTML, CSS, etc.)
frontend_dir = os.path.join(parent_dir, 'frontend')

app = Flask(__name__, 
            template_folder=frontend_dir,
            static_folder=frontend_dir) 

CORS(app)
app.config['SECRET_KEY'] = 'votre_cle_secrete_ici'

db = Database()

# --- Modèles de données (inchangés) ---
class User:
    def __init__(self, id, name, email, phone, user_type):
        self.id = id
        self.name = name
        self.email = email
        self.phone = phone
        self.user_type = user_type

class Agent:
    def __init__(self, id, name, email, phone, experience, bio, rating, location):
        self.id = id
        self.name = name
        self.email = email
        self.phone = phone
        self.experience = experience
        self.bio = bio
        self.rating = rating
        self.location = location

# --- Routes Frontend pour servir les fichiers HTML (RÉTABLIES) ---

@app.route('/')
def index():
    """Charge et sert le fichier index.html qui se trouve dans le dossier 'frontend'."""
    try:
        return render_template('index.html')
    except exceptions.TemplateNotFound as e:
        return (f"Erreur TemplateNotFound: Le fichier {e} est introuvable. "
                f"Vérifiez qu'il se trouve bien dans le dossier {frontend_dir}."), 500
    except Exception as e:
        return f"Erreur lors du chargement de index.html: {e}", 500

@app.route('/<path:filename>')
def serve_files(filename):
    """Sert les autres fichiers HTML, CSS, JS et Images depuis le dossier 'frontend'."""
    
    # 1. Tente de rendre en tant que template si c'est un fichier HTML
    if filename.endswith('.html'):
        try:
            return render_template(filename)
        except exceptions.TemplateNotFound:
            pass # Si ce n'est pas un template, on passe au service de fichier statique

    # 2. Tente de servir en tant que fichier statique (images, css, js)
    try:
        return send_from_directory(frontend_dir, filename)
    except Exception:
        pass
        
    return "Fichier non trouvé", 404 # Fallback

# --- Routes d'authentification (inchangées) ---

@app.route('/api/auth/register/client', methods=['POST'])
def register_client():
    try:
        data = request.get_json()
        
        # Validation des données (Source de l'erreur 400)
        required_fields = ['name', 'email', 'phone', 'password']
        for field in required_fields:
            if field not in data:
                return jsonify({'error': f'Le champ {field} est requis'}), 400
        
        # Vérifier si l'email existe déjà
        if db.get_user_by_email(data['email']):
            return jsonify({'error': 'Cet email est déjà utilisé'}), 400
        
        # Hasher le mot de passe
        hashed_password = bcrypt.hashpw(data['password'].encode('utf-8'), bcrypt.gensalt())
        
        # Créer l'utilisateur
        user_id = db.create_user({
            'name': data['name'],
            'email': data['email'],
            'phone': data['phone'],
            'password': hashed_password.decode('utf-8'),
            'user_type': 'client'
        })
        
        # Générer le token JWT
        token = jwt.encode({
            'user_id': user_id,
            'exp': datetime.utcnow() + timedelta(days=30)
        }, app.config['SECRET_KEY'], algorithm='HS256')
        
        return jsonify({
            'token': token,
            'user': {
                'id': user_id,
                'name': data['name'],
                'email': data['email'],
                'phone': data['phone'],
                'type': 'client'
            }
        }), 201
        
    except Exception as e:
        # NOTE: Si request.get_json() échoue car le JSON est malformé, 
        # cette exception catchera l'erreur et renverra un 500.
        return jsonify({'error': str(e)}), 500

@app.route('/api/auth/register/agent', methods=['POST'])
def register_agent():
    try:
        data = request.get_json()
        
        # Validation des données (Source de l'erreur 400)
        required_fields = ['name', 'email', 'phone', 'password', 'experience']
        for field in required_fields:
            if field not in data:
                return jsonify({'error': f'Le champ {field} est requis'}), 400
        
        # Vérifier si l'email existe déjà
        if db.get_user_by_email(data['email']):
            return jsonify({'error': 'Cet email est déjà utilisé'}), 400
        
        # Hasher le mot de passe
        hashed_password = bcrypt.hashpw(data['password'].encode('utf-8'), bcrypt.gensalt())
        
        # Créer l'utilisateur
        user_id = db.create_user({
            'name': data['name'],
            'email': data['email'],
            'phone': data['phone'],
            'password': hashed_password.decode('utf-8'),
            'user_type': 'agent'
        })
        
        # Créer le profil agent
        db.create_agent({
            'user_id': user_id,
            'experience': data['experience'],
            'bio': data.get('bio', ''),
            'rating': 0,
            'is_available': True
        })
        
        # Générer le token JWT
        token = jwt.encode({
            'user_id': user_id,
            'exp': datetime.utcnow() + timedelta(days=30)
        }, app.config['SECRET_KEY'], algorithm='HS256')
        
        return jsonify({
            'token': token,
            'user': {
                'id': user_id,
                'name': data['name'],
                'email': data['email'],
                'phone': data['phone'],
                'type': 'agent'
            }
        }), 201
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/auth/login', methods=['POST'])
def login():
    try:
        data = request.get_json()
        
        # Validation
        if 'email' not in data or 'password' not in data:
            return jsonify({'error': 'Email et mot de passe requis'}), 400
        
        # Récupérer l'utilisateur
        user = db.get_user_by_email(data['email'])
        if not user:
            return jsonify({'error': 'Utilisateur non trouvé'}), 404
        
        # Vérifier le mot de passe
        if not bcrypt.checkpw(data['password'].encode('utf-8'), user['password'].encode('utf-8')):
            return jsonify({'error': 'Mot de passe incorrect'}), 401
        
        # Générer le token
        token = jwt.encode({
            'user_id': user['id'],
            'exp': datetime.utcnow() + timedelta(days=30)
        }, app.config['SECRET_KEY'], algorithm='HS256')
        
        return jsonify({
            'token': token,
            'user': {
                'id': user['id'],
                'name': user['name'],
                'email': user['email'],
                'phone': user['phone'],
                'type': user['user_type']
            }
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# Routes des agents
@app.route('/api/agents/nearby', methods=['GET'])
def get_nearby_agents():
    try:
        # Simuler la récupération d'agents à proximité
        agents = db.get_available_agents()
        
        # Ajouter des données simulées pour la démo
        for agent in agents:
            # S'assurer que les clés existent avant d'y accéder
            agent.setdefault('distance', round(random.uniform(0.5, 5.0), 1))
            agent.setdefault('price', 500 + (agent['distance'] * 150))
            agent.setdefault('reviews', random.randint(10, 100))
        
        return jsonify(agents)
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/agents/<int:agent_id>', methods=['GET'])
def get_agent(agent_id):
    try:
        agent = db.get_agent_by_id(agent_id)
        if not agent:
            return jsonify({'error': 'Agent non trouvé'}), 404
        
        return jsonify(agent)
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# Routes des réservations
@app.route('/api/bookings', methods=['POST'])
def create_booking():
    try:
        data = request.get_json()
        
        # Validation
        required_fields = ['client_id', 'agent_id', 'start_location', 'end_location', 'distance']
        for field in required_fields:
            if field not in data:
                return jsonify({'error': f'Le champ {field} est requis'}), 400
        
        # Calcul du prix
        base_price = 500
        price_per_km = 150
        total_price = base_price + (data['distance'] * price_per_km)
        
        # Créer la réservation
        booking_id = db.create_booking({
            'client_id': data['client_id'],
            'agent_id': data['agent_id'],
            'start_location': data['start_location'],
            'end_location': data['end_location'],
            'distance': data['distance'],
            'price': total_price,
            'status': 'pending'
        })
        
        return jsonify({
            'booking_id': booking_id,
            'price': total_price,
            'status': 'pending'
        }), 201
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# Middleware pour vérifier l'authentification
def require_auth(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        token = request.headers.get('Authorization')
        
        if not token:
            return jsonify({'error': 'Token manquant'}), 401
        
        try:
            token = token.replace('Bearer ', '')
            payload = jwt.decode(token, app.config['SECRET_KEY'], algorithms=['HS256'])
            request.user_id = payload['user_id']
        except jwt.ExpiredSignatureError:
            return jsonify({'error': 'Token expiré'}), 401
        except jwt.InvalidTokenError:
            return jsonify({'error': 'Token invalide'}), 401
        
        return f(*args, **kwargs)
    return decorated_function

if __name__ == '__main__':
    app.run(debug=True, port=5000)