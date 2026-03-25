"""initial auth schema

Revision ID: 2acec2a733ab
Revises: 
Create Date: 2026-03-25 13:12:16.825381

"""
import sqlalchemy as sa
from alembic import op


# revision identifiers, used by Alembic.
revision = '2acec2a733ab'
down_revision = None
branch_labels = None
depends_on = None


def upgrade():
    bind = op.get_bind()
    inspector = sa.inspect(bind)

    if not inspector.has_table("users"):
        op.create_table(
            "users",
            sa.Column("id", sa.Integer(), primary_key=True),
            sa.Column("username", sa.String(length=40), nullable=False, unique=True),
            sa.Column("email", sa.String(length=255), nullable=False, unique=True),
            sa.Column("password_hash", sa.String(length=255), nullable=False),
            sa.Column("profile_image", sa.String(length=255), nullable=True),
            sa.Column("email_confirmed", sa.Boolean(), nullable=False, server_default=sa.false()),
            sa.Column("email_confirmed_at", sa.DateTime(timezone=True), nullable=True),
            sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
            sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
            sa.Column("last_login_at", sa.DateTime(timezone=True), nullable=True),
        )
    else:
        user_columns = {column["name"] for column in inspector.get_columns("users")}
        with op.batch_alter_table("users") as batch_op:
            if "email" not in user_columns:
                batch_op.add_column(sa.Column("email", sa.String(length=255), nullable=True))
            if "password_hash" not in user_columns:
                batch_op.add_column(sa.Column("password_hash", sa.String(length=255), nullable=True))
            if "profile_image" not in user_columns:
                batch_op.add_column(sa.Column("profile_image", sa.String(length=255), nullable=True))
            if "email_confirmed" not in user_columns:
                batch_op.add_column(sa.Column("email_confirmed", sa.Boolean(), nullable=False, server_default=sa.false()))
            if "email_confirmed_at" not in user_columns:
                batch_op.add_column(sa.Column("email_confirmed_at", sa.DateTime(timezone=True), nullable=True))
            if "last_login_at" not in user_columns:
                batch_op.add_column(sa.Column("last_login_at", sa.DateTime(timezone=True), nullable=True))

    if not inspector.has_table("login_attempts"):
        op.create_table(
            "login_attempts",
            sa.Column("id", sa.Integer(), nullable=False),
            sa.Column("identifier", sa.String(length=255), nullable=False),
            sa.Column("ip_address", sa.String(length=64), nullable=False),
            sa.Column("successful", sa.Boolean(), nullable=False),
            sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
            sa.PrimaryKeyConstraint("id"),
        )
        with op.batch_alter_table("login_attempts") as batch_op:
            batch_op.create_index(batch_op.f("ix_login_attempts_created_at"), ["created_at"], unique=False)
            batch_op.create_index(batch_op.f("ix_login_attempts_identifier"), ["identifier"], unique=False)
            batch_op.create_index(batch_op.f("ix_login_attempts_ip_address"), ["ip_address"], unique=False)

    if not inspector.has_table("auth_tokens"):
        op.create_table(
            "auth_tokens",
            sa.Column("id", sa.Integer(), nullable=False),
            sa.Column("user_id", sa.Integer(), nullable=False),
            sa.Column("purpose", sa.String(length=32), nullable=False),
            sa.Column("token_hash", sa.String(length=128), nullable=False),
            sa.Column("expires_at", sa.DateTime(timezone=True), nullable=False),
            sa.Column("used_at", sa.DateTime(timezone=True), nullable=True),
            sa.Column("invalidated_at", sa.DateTime(timezone=True), nullable=True),
            sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
            sa.ForeignKeyConstraint(["user_id"], ["users.id"], ondelete="CASCADE"),
            sa.PrimaryKeyConstraint("id"),
        )
        with op.batch_alter_table("auth_tokens") as batch_op:
            batch_op.create_index(batch_op.f("ix_auth_tokens_purpose"), ["purpose"], unique=False)
            batch_op.create_index(batch_op.f("ix_auth_tokens_token_hash"), ["token_hash"], unique=True)
            batch_op.create_index(batch_op.f("ix_auth_tokens_user_id"), ["user_id"], unique=False)


def downgrade():
    bind = op.get_bind()
    inspector = sa.inspect(bind)

    if inspector.has_table("auth_tokens"):
        with op.batch_alter_table("auth_tokens") as batch_op:
            batch_op.drop_index(batch_op.f("ix_auth_tokens_user_id"))
            batch_op.drop_index(batch_op.f("ix_auth_tokens_token_hash"))
            batch_op.drop_index(batch_op.f("ix_auth_tokens_purpose"))
        op.drop_table("auth_tokens")

    if inspector.has_table("login_attempts"):
        with op.batch_alter_table("login_attempts") as batch_op:
            batch_op.drop_index(batch_op.f("ix_login_attempts_ip_address"))
            batch_op.drop_index(batch_op.f("ix_login_attempts_identifier"))
            batch_op.drop_index(batch_op.f("ix_login_attempts_created_at"))
        op.drop_table("login_attempts")
