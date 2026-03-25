from __future__ import annotations

from flask import Blueprint, current_app, make_response, redirect, render_template, request, url_for
from flask_login import current_user, login_required


main_bp = Blueprint("main", __name__)


@main_bp.route("/home")
def home():
    if current_user.is_authenticated:
        return redirect(url_for("web.index"))
    return redirect(url_for("auth.login"))


@main_bp.route("/dashboard")
@login_required
def dashboard():
    return redirect(url_for("main.platform"))


@main_bp.route("/plataforma")
@login_required
def platform():
    return redirect(url_for("web.index"))


@main_bp.route("/cookies/consent", methods=["POST"])
def cookie_consent():
    target = request.form.get("next") or url_for("main.home")
    response = make_response(redirect(target))
    response.set_cookie(
        "cookie_consent",
        "accepted",
        max_age=60 * 60 * 24 * 365,
        secure=bool(current_app.config.get("SESSION_COOKIE_SECURE", False)) or bool(request.is_secure),
        httponly=False,
        samesite="Lax",
    )
    return response


@main_bp.route("/privacy")
def privacy_policy():
    return render_template("privacy.html")
