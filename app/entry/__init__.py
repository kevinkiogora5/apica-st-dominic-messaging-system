from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS
from app.models.Extension import db, cors
from app.entry.entry import register_routes
from app.config import Config_by_name
from flask import send_from_directory
import os


def create_app(config_name="development"):
    app = Flask(__name__)
    app.config.from_object(Config_by_name[config_name])

    # Database
    db.init_app(app)

    # CORS
    cors.init_app(app, resources={
        r"/*": {"origins": ["http://localhost:3000", "http://192.168.1.209:3000"]}
    }, supports_credentials=True)

    # ---------- File Upload Config ----------
    UPLOAD_FOLDER = os.path.join(os.getcwd(), "uploads")
    if not os.path.exists(UPLOAD_FOLDER):
        os.makedirs(UPLOAD_FOLDER)

    app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
    app.config["MAX_CONTENT_LENGTH"] = 16 * 1024 * 1024  # 16 MB max upload size

        # ---------- Serve Uploaded Images ----------
    @app.route('/uploads/<path:filename>')
    def uploaded_file(filename):
        return send_from_directory(app.config['UPLOAD_FOLDER'], filename)

    # Register routes
    register_routes(app)

    return app
