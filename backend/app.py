from flask import Flask
from flask_cors import CORS
from config import Config
from database import db
from routes import routes
from dotenv import load_dotenv
import os

load_dotenv()  # Carga el .env

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    CORS(app)
    db.init_app(app)

    with app.app_context():
        db.create_all()

    app.register_blueprint(routes)
    return app

if __name__ == "__main__":
    app = create_app()
    app.run(host=os.getenv('FLASK_RUN_HOST', '127.0.0.1'), port=int(os.getenv('FLASK_RUN_PORT', 5000)), debug=True)
