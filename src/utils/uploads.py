from __future__ import annotations

import importlib
from io import BytesIO
from pathlib import Path
from uuid import uuid4

from flask import current_app, url_for
from PIL import Image, UnidentifiedImageError
from werkzeug.datastructures import FileStorage


SAFE_IMAGE_MIME = {
    "jpeg": "image/jpeg",
    "png": "image/png",
    "gif": "image/gif",
    "webp": "image/webp",
}


def save_validated_profile_image(image_file: FileStorage, upload_dir: Path, allowed_extensions: set[str]) -> str:
    image_bytes = image_file.read()
    if not image_bytes:
        raise ValueError("Arquivo de imagem vazio.")

    max_size = int(current_app.config.get("MAX_CONTENT_LENGTH", 2 * 1024 * 1024))
    if len(image_bytes) > max_size:
        raise ValueError("Arquivo excede o tamanho maximo permitido.")

    extension, sanitized_bytes, content_type = _sanitize_and_validate_image(image_bytes, allowed_extensions)

    provider = str(current_app.config.get("UPLOAD_PROVIDER", "local")).lower()
    if provider == "s3":
        return _save_to_s3(sanitized_bytes, extension, content_type)
    if provider == "cloudinary":
        return _save_to_cloudinary(sanitized_bytes, extension)

    upload_dir.mkdir(parents=True, exist_ok=True)
    filename = f"{uuid4().hex}.{extension}"
    destination = upload_dir / filename
    destination.write_bytes(sanitized_bytes)
    return f"uploads/{filename}"


def resolve_profile_image_url(profile_image: str | None) -> str:
    if not profile_image:
        return ""
    if profile_image.startswith("http://") or profile_image.startswith("https://"):
        return profile_image
    if profile_image.startswith("cloudinary:"):
        return _cloudinary_delivery_url(profile_image.removeprefix("cloudinary:"))
    if profile_image.startswith("s3:"):
        return _s3_delivery_url(profile_image.removeprefix("s3:"))
    return url_for("static", filename=profile_image)


def delete_profile_image(profile_image: str | None) -> None:
    if not profile_image:
        return

    if profile_image.startswith("cloudinary:"):
        _delete_from_cloudinary(profile_image.removeprefix("cloudinary:"))
        return
    if profile_image.startswith("s3:"):
        _delete_from_s3(profile_image.removeprefix("s3:"))
        return

    _delete_local_file(profile_image)


def _sanitize_and_validate_image(image_bytes: bytes, allowed_extensions: set[str]) -> tuple[str, bytes, str]:
    try:
        with Image.open(BytesIO(image_bytes)) as image:
            image.verify()
        with Image.open(BytesIO(image_bytes)) as image:
            image_format = (image.format or "").lower()
            if image_format not in SAFE_IMAGE_MIME:
                raise ValueError("Formato de imagem nao permitido.")

            extension = "jpg" if image_format == "jpeg" else image_format
            if extension not in allowed_extensions:
                raise ValueError("Formato de imagem nao permitido.")

            # Reload and re-encode image to strip metadata and dangerous payloads.
            image = image.convert("RGB") if image_format in {"jpeg", "jpg", "webp"} else image.copy()
            if image.width * image.height > 12_000_000:
                raise ValueError("Imagem excede dimensoes seguras.")

            output = BytesIO()
            save_format = "JPEG" if extension == "jpg" else extension.upper()
            save_kwargs = {"optimize": True}
            if save_format in {"JPEG", "WEBP"}:
                save_kwargs["quality"] = 90
            image.save(output, format=save_format, **save_kwargs)
            sanitized = output.getvalue()
            content_type = SAFE_IMAGE_MIME[image_format]
            return extension, sanitized, content_type
    except (UnidentifiedImageError, OSError, ValueError) as exc:
        if isinstance(exc, ValueError):
            raise
        raise ValueError("Arquivo invalido. Envie uma imagem valida.") from exc


def _save_to_s3(image_bytes: bytes, extension: str, content_type: str) -> str:
    boto3 = importlib.import_module("boto3")
    bucket = str(current_app.config.get("S3_BUCKET_NAME", ""))
    if not bucket:
        raise ValueError("S3_BUCKET_NAME nao configurado.")

    prefix = str(current_app.config.get("S3_OBJECT_PREFIX", "uploads")).strip("/")
    key = f"{prefix}/{uuid4().hex}.{extension}" if prefix else f"{uuid4().hex}.{extension}"

    client = boto3.client(
        "s3",
        region_name=current_app.config.get("S3_REGION") or None,
        aws_access_key_id=current_app.config.get("S3_ACCESS_KEY_ID") or None,
        aws_secret_access_key=current_app.config.get("S3_SECRET_ACCESS_KEY") or None,
        endpoint_url=current_app.config.get("S3_ENDPOINT_URL") or None,
    )
    client.put_object(Bucket=bucket, Key=key, Body=image_bytes, ContentType=content_type)
    return f"s3:{key}"


def _delete_from_s3(key: str) -> None:
    boto3 = importlib.import_module("boto3")
    bucket = str(current_app.config.get("S3_BUCKET_NAME", ""))
    if not bucket:
        return

    client = boto3.client(
        "s3",
        region_name=current_app.config.get("S3_REGION") or None,
        aws_access_key_id=current_app.config.get("S3_ACCESS_KEY_ID") or None,
        aws_secret_access_key=current_app.config.get("S3_SECRET_ACCESS_KEY") or None,
        endpoint_url=current_app.config.get("S3_ENDPOINT_URL") or None,
    )
    client.delete_object(Bucket=bucket, Key=key)


def _s3_delivery_url(key: str) -> str:
    base_url = str(current_app.config.get("PUBLIC_UPLOAD_BASE_URL", "")).rstrip("/")
    if base_url:
        return f"{base_url}/{key}"

    bucket = str(current_app.config.get("S3_BUCKET_NAME", ""))
    endpoint = str(current_app.config.get("S3_ENDPOINT_URL", "")).rstrip("/")
    region = str(current_app.config.get("S3_REGION", ""))
    if endpoint:
        return f"{endpoint}/{bucket}/{key}"
    if bucket and region:
        return f"https://{bucket}.s3.{region}.amazonaws.com/{key}"
    if bucket:
        return f"https://{bucket}.s3.amazonaws.com/{key}"
    return ""


def _save_to_cloudinary(image_bytes: bytes, extension: str) -> str:
    cloudinary = importlib.import_module("cloudinary")
    uploader = importlib.import_module("cloudinary.uploader")

    cloudinary.config(
        cloud_name=current_app.config.get("CLOUDINARY_CLOUD_NAME"),
        api_key=current_app.config.get("CLOUDINARY_API_KEY"),
        api_secret=current_app.config.get("CLOUDINARY_API_SECRET"),
        secure=True,
    )

    folder = str(current_app.config.get("CLOUDINARY_FOLDER", "pythontrainer")).strip("/")
    public_id = f"{folder}/{uuid4().hex}" if folder else uuid4().hex
    result = uploader.upload(
        BytesIO(image_bytes),
        resource_type="image",
        public_id=public_id,
        overwrite=False,
        format=extension,
    )
    return f"cloudinary:{result['public_id']}"


def _delete_from_cloudinary(public_id: str) -> None:
    cloudinary = importlib.import_module("cloudinary")
    uploader = importlib.import_module("cloudinary.uploader")

    cloudinary.config(
        cloud_name=current_app.config.get("CLOUDINARY_CLOUD_NAME"),
        api_key=current_app.config.get("CLOUDINARY_API_KEY"),
        api_secret=current_app.config.get("CLOUDINARY_API_SECRET"),
        secure=True,
    )
    uploader.destroy(public_id, resource_type="image")


def _cloudinary_delivery_url(public_id: str) -> str:
    cloud_name = str(current_app.config.get("CLOUDINARY_CLOUD_NAME", ""))
    if not cloud_name:
        return ""
    return f"https://res.cloudinary.com/{cloud_name}/image/upload/{public_id}"


def _delete_local_file(profile_image: str) -> None:
    upload_folder = Path(current_app.config["UPLOAD_FOLDER"]).resolve()
    static_folder = Path(current_app.static_folder).resolve()
    image_path = (static_folder / profile_image).resolve()
    if upload_folder not in image_path.parents:
        return
    if image_path.exists():
        image_path.unlink()
