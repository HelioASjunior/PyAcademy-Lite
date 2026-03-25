from __future__ import annotations

from flask import Flask, render_template


def register_error_handlers(app: Flask) -> None:
    @app.errorhandler(429)
    def too_many_requests(error):
        retry_after = getattr(error, "retry_after", None)
        return render_template("errors/429.html", retry_after=retry_after), 429

    @app.errorhandler(403)
    def forbidden(_error):
        return render_template("errors/403.html"), 403

    @app.errorhandler(404)
    def not_found(_error):
        return render_template("errors/404.html"), 404

    @app.errorhandler(413)
    def payload_too_large(_error):
        return render_template("errors/413.html"), 413

    @app.errorhandler(500)
    def internal_error(_error):
        return render_template("errors/500.html"), 500
