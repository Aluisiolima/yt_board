from flask import Flask


def create_app() -> Flask:
    app = Flask(__name__, static_folder='../static', template_folder='../templates')

    # Import and register blueprints here
    from src.router import router

    app.register_blueprint(router)

    return app
