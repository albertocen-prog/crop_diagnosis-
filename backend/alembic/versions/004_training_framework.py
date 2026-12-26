from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

revision = "004"
down_revision = "003"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.add_column("diagnoses", sa.Column("model_version", sa.String(100), nullable=False, server_default="placeholder-v0"))
    op.add_column("diagnoses", sa.Column("predicted_code", sa.String(100), nullable=True))
    op.add_column("diagnoses", sa.Column("confidence", sa.Float(), nullable=True))

    op.create_table(
        "training_runs",
        sa.Column("id", postgresql.UUID(as_uuid=True), primary_key=True),
        sa.Column("status", sa.String(32), nullable=False, server_default="curated-awaiting-training"),
        sa.Column("created_by", postgresql.UUID(as_uuid=True), sa.ForeignKey("users.id", ondelete="RESTRICT"), nullable=False),
        sa.Column("feedback_count", sa.Integer(), nullable=False),
        sa.Column("manifest", postgresql.JSONB(), nullable=False),
        sa.Column("artifact_uri", sa.String(1024)),
        sa.Column("evaluation", postgresql.JSONB()),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
    )
    op.create_index("ix_training_runs_status", "training_runs", ["status"])


def downgrade() -> None:
    op.drop_index("ix_training_runs_status", table_name="training_runs")
    op.drop_table("training_runs")
    op.drop_column("diagnoses", "confidence")
    op.drop_column("diagnoses", "predicted_code")
    op.drop_column("diagnoses", "model_version")
