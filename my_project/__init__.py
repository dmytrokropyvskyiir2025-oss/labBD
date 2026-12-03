from flask import Flask

from my_project.utils.config import build_db_uri, load_config
from my_project.utils.errors import register_error_handlers
from my_project.utils.extensions import db


def create_app(config_path=None):
    app = Flask(__name__)
    cfg = load_config(config_path)

    app.config["APP_SETTINGS"] = cfg
    app.config["SQLALCHEMY_DATABASE_URI"] = build_db_uri(cfg)
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    app.json.sort_keys = False
    app.json.ensure_ascii = False

    db.init_app(app)

    from my_project.airbnb import domain
    from my_project.airbnb.route import register_routes
    from my_project.ui import register_ui

    register_routes(app)
    register_ui(app)
    register_error_handlers(app)
    return app
