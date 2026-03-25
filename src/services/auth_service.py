"""PT-BR: Servicos de autenticacao, hashing e upload seguro de imagens.
EN: Authentication, password hashing, and secure image upload services.
"""

from __future__ import annotations

from io import BytesIO
from pathlib import Path
from uuid import uuid4

from flask import current_app
from PIL import Image, UnidentifiedImageError
from werkzeug.datastructures import FileStorage
from werkzeug.security import check_password_hash, generate_password_hash

from src.repositories.auth_repository import create_or_activate_user, get_user_by_login, update_profile_image

_FORMAT_EXTENSIONS = {
    "jpeg": "jpg",
    "png": "png",
    "gif": "gif",
    "webp": "webp",
}


def normalize_username(username: str) -> str:
    return " ".join((username or "").strip().split())[:40]


def normalize_email(email: str) -> str:
    return (email or "").strip().lower()


def build_profile_image_url(profile_image: str | None) -> str:
    return f"/static/{profile_image}" if profile_image else ""


def register_user(username: str, email: str, password: str, image_file: FileStorage | None):
    username = normalize_username(username)
    email = normalize_email(email)
    password = (password or "").strip()

    if not username:
        return None, "username_required"
    if not email or "@" not in email:
        return None, "email_invalid"
    if len(password) < 6:
        return None, "password_too_short"
    if image_file is None or not image_file.filename:
        return None, "profile_image_required"

    profile_image = save_profile_image(image_file)
    password_hash = generate_password_hash(password)
    user, error = create_or_activate_user(username, email, password_hash, profile_image)
    if error:
        delete_profile_image(profile_image)
    return user, error


def authenticate_user(identifier: str, password: str):
    identifier = (identifier or "").strip()
    password = (password or "").strip()

    if not identifier or not password:
        return None

    user = get_user_by_login(identifier)
    if not user or not user.get("password_hash"):
        return None
    if not check_password_hash(user["password_hash"], password):
        return None
    return user


def replace_profile_image(user_id: int, current_image: str | None, image_file: FileStorage | None):
    if image_file is None or not image_file.filename:
        return None, "profile_image_required"

    new_profile_image = save_profile_image(image_file)
    user = update_profile_image(user_id, new_profile_image)
    if current_image and current_image != new_profile_image:
        delete_profile_image(current_image)
    return user, None


def save_profile_image(image_file: FileStorage) -> str:
    image_bytes = image_file.read()
    if not image_bytes:
        raise ValueError("empty_image")

    try:
        with Image.open(BytesIO(image_bytes)) as image:
            image.verify()
        with Image.open(BytesIO(image_bytes)) as image:
            image_format = (image.format or "").lower()
    except UnidentifiedImageError as exc:
        raise ValueError("invalid_image") from exc

    extension = _FORMAT_EXTENSIONS.get(image_format)
    allowed_extensions = current_app.config.get("ALLOWED_IMAGE_EXTENSIONS", set())
    if not extension or extension not in allowed_extensions:
        raise ValueError("invalid_image")

    upload_folder = Path(current_app.config["UPLOAD_FOLDER"])
    upload_folder.mkdir(parents=True, exist_ok=True)
    filename = f"{uuid4().hex}.{extension}"
    destination = upload_folder / filename
    destination.write_bytes(image_bytes)
    return f"uploads/{filename}"


def delete_profile_image(profile_image: str | None) -> None:
    if not profile_image:
        return

    upload_folder = Path(current_app.config["UPLOAD_FOLDER"]).resolve()
    image_path = (Path(current_app.static_folder) / profile_image).resolve()
    if upload_folder not in image_path.parents:
        return
    if image_path.exists():
        image_path.unlink()