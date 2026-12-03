from my_project import create_app

app = create_app()

if __name__ == "__main__":
    flask_cfg = app.config["APP_SETTINGS"].get("flask", {})
    app.run(
        host=flask_cfg.get("host", "0.0.0.0"),
        port=int(flask_cfg.get("port", 5000)),
        debug=bool(flask_cfg.get("debug", True)),
    )
