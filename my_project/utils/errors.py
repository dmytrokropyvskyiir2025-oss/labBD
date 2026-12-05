from flask import jsonify
from werkzeug.exceptions import HTTPException


class ApiError(Exception):

    def __init__(self, status_code, message):
        super().__init__(message)
        self.status_code = status_code
        self.message = message


def translate_mysql_error(code, text):
    if code == 1062:
        return ApiError(409, f"Duplicate value violates a unique constraint: {text}")
    if code == 1451:
        return ApiError(409, "Cannot delete or update: record is referenced by other records")
    if code == 1452:
        return ApiError(400, "Referenced record does not exist (foreign key violation)")
    if code == 1644:
        status = 409 if ("cannot be deleted" in text or "forbidden" in text) else 400
        return ApiError(status, text)
    if code in (3819, 4025):
        return ApiError(400, f"Check constraint violated: {text}")
    return ApiError(400, f"Database error: {text}")


def translate_integrity_error(err):
    orig = getattr(err, "orig", None)
    args = getattr(orig, "args", ())
    code = args[0] if args else None
    text = str(args[1]) if len(args) > 1 else str(err)
    return translate_mysql_error(code, text)


def register_error_handlers(app):
    @app.errorhandler(ApiError)
    def handle_api_error(e):
        return jsonify({"error": e.message}), e.status_code

    @app.errorhandler(HTTPException)
    def handle_http_error(e):
        return jsonify({"error": e.description}), e.code

    @app.errorhandler(Exception)
    def handle_unexpected(e):
        app.logger.exception(e)
        return jsonify({"error": "Internal server error"}), 500
