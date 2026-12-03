import os
from urllib.parse import quote_plus

import yaml

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
DEFAULT_CONFIG_PATH = os.path.join(ROOT_DIR, "config", "app.yml")


def load_config(path=None):
    path = path or os.environ.get("APP_CONFIG") or DEFAULT_CONFIG_PATH
    with open(path, encoding="utf-8") as f:
        cfg = yaml.safe_load(f) or {}
    mysql = cfg.setdefault("mysql", {})
    env_map = {"host": "DB_HOST", "port": "DB_PORT", "user": "DB_USER",
               "password": "DB_PASSWORD", "database": "DB_NAME"}
    for key, env in env_map.items():
        if os.environ.get(env) is not None:
            mysql[key] = os.environ[env]
    return cfg


def build_db_uri(cfg):
    m = cfg["mysql"]
    return "mysql+pymysql://{user}:{password}@{host}:{port}/{database}?charset=utf8mb4".format(
        user=quote_plus(str(m["user"])),
        password=quote_plus(str(m.get("password", ""))),
        host=m["host"],
        port=m.get("port", 3306),
        database=m["database"],
    )
