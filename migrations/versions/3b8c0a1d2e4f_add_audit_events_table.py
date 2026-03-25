"""Add audit_events table

Revision ID: 3b8c0a1d2e4f
Revises: 2acec2a733ab
Create Date: 2026-03-25 20:00:00.000000

"""
import sqlalchemy as sa
from alembic import op


# revision identifiers, used by Alembic.
revision = '3b8c0a1d2e4f'
down_revision = '2acec2a733ab'
branch_labels = None
depends_on = None


def upgrade():
    bind = op.get_bind()
    inspector = sa.inspect(bind)

    if not inspector.has_table("audit_events"):
        op.create_table(
            "audit_events",
            sa.Column("id", sa.Integer(), primary_key=True),
            sa.Column("event_type", sa.String(length=64), nullable=False),
            sa.Column("status", sa.String(length=24), nullable=False),
            sa.Column("user_id", sa.Integer(), nullable=True),
            sa.Column("ip_address", sa.String(length=64), nullable=True),
            sa.Column("user_agent", sa.String(length=255), nullable=True),
            sa.Column("metadata_json", sa.Text(), nullable=True),
            sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
            sa.ForeignKeyConstraint(["user_id"], ["users.id"], ondelete="SET NULL"),
            sa.PrimaryKeyConstraint("id"),
        )
        with op.batch_alter_table("audit_events") as batch_op:
            batch_op.create_index(batch_op.f("ix_audit_events_created_at"), ["created_at"], unique=False)
            batch_op.create_index(batch_op.f("ix_audit_events_event_type"), ["event_type"], unique=False)
            batch_op.create_index(batch_op.f("ix_audit_events_ip_address"), ["ip_address"], unique=False)
            batch_op.create_index(batch_op.f("ix_audit_events_status"), ["status"], unique=False)
            batch_op.create_index(batch_op.f("ix_audit_events_user_id"), ["user_id"], unique=False)


def downgrade():
    bind = op.get_bind()
    inspector = sa.inspect(bind)

    if inspector.has_table("audit_events"):
        with op.batch_alter_table("audit_events") as batch_op:
            batch_op.drop_index(batch_op.f("ix_audit_events_user_id"))
            batch_op.drop_index(batch_op.f("ix_audit_events_status"))
            batch_op.drop_index(batch_op.f("ix_audit_events_ip_address"))
            batch_op.drop_index(batch_op.f("ix_audit_events_event_type"))
            batch_op.drop_index(batch_op.f("ix_audit_events_created_at"))
        op.drop_table("audit_events")
