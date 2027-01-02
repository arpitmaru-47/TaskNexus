from flask import Flask



def create_app():
    app = Flask(__name__)

    app.config["JSON_SORT_KEYS"] = False

    from app.config import Config
    app.config.from_object(Config)

    from app.routes import main
    app.register_blueprint(main)

    from app.metrics import init_metrics
    init_metrics(app)

    return app
