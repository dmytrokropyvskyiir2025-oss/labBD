from flask import Response


def register_ui(app):

    @app.get("/")
    def index():
        rows = []
        for rule in sorted(app.url_map.iter_rules(), key=lambda r: r.rule):
            if rule.endpoint == "static" or not rule.rule.startswith("/api"):
                continue
            methods = ",".join(sorted(m for m in rule.methods if m not in ("HEAD", "OPTIONS")))
            rows.append(f"<tr><td>{methods}</td><td><code>{rule.rule}</code></td></tr>")
        html = (
            "<!doctype html><meta charset='utf-8'><title>Airbnb API</title>"
            "<h1>Airbnb Back-End API</h1><table border='1' cellpadding='4' cellspacing='0'>"
            "<tr><th>Methods</th><th>URL</th></tr>" + "".join(rows) + "</table>"
        )
        return Response(html, mimetype="text/html")
