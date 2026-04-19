from pathlib import Path

from flask import Flask
from flask_sqlalchemy import SQLAlchemy

from config import Config


db = SQLAlchemy()


def create_app(config_class=Config):
    """Create and configure the Flask application."""
    app = Flask(__name__)
    app.config.from_object(config_class)

    db.init_app(app)

    from app.routes import blog_bp

    app.register_blueprint(blog_bp)

    _ensure_sqlite_directory(app.config["SQLALCHEMY_DATABASE_URI"])

    with app.app_context():
        db.create_all()

    return app


def _ensure_sqlite_directory(database_uri):
    if not database_uri.startswith("sqlite:///") or database_uri == "sqlite:///:memory:":
        return

    database_path = Path(database_uri.replace("sqlite:///", "", 1))
    database_path.parent.mkdir(parents=True, exist_ok=True)
