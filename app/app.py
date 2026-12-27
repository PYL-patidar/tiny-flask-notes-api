from flask import Flask

from app.models.notes import init_db
from app.routers.main import main_bp
from app.routers.notes import notes_bp


def create_app(initialize_database=True):
    app = Flask(__name__)

    # Register API blueprints
    app.register_blueprint(main_bp)
    app.register_blueprint(notes_bp)

    # Initialize database only when required
    if initialize_database:
        with app.app_context():
            init_db()

    return app



if __name__ == "__main__":
    app = create_app()
    app.run(host="0.0.0.0", port=8000)