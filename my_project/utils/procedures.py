from decimal import Decimal

from pymysql.err import MySQLError

from my_project.utils.errors import translate_mysql_error
from my_project.utils.extensions import db


def _plain(value):
    return float(value) if isinstance(value, Decimal) else value


def call_procedure(name, args=()):
    conn = db.engine.raw_connection()
    try:
        cursor = conn.cursor()
        try:
            cursor.callproc(name, tuple(args))
            rows = []
            if cursor.description:
                columns = [c[0] for c in cursor.description]
                rows = [{col: _plain(val) for col, val in zip(columns, row)} for row in cursor.fetchall()]
            while cursor.nextset():
                pass
            conn.commit()
            return rows
        finally:
            cursor.close()
    except MySQLError as e:
        conn.rollback()
        code = e.args[0] if e.args else None
        text = str(e.args[1]) if len(e.args) > 1 else str(e)
        raise translate_mysql_error(code, text)
    finally:
        conn.close()
