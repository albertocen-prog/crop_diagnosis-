from sqlalchemy import Boolean, DateTime, ForeignKey, Float, Integer, String, Text, Uuid, func, JSON
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    pass


class User(Base):
    __tablename__ = "users"

    id: Mapped[str] = mapped_column(Uuid, primary_key=True)
    email: Mapped[str] = mapped_column(String(320), unique=True, index=True)
    password_hash: Mapped[str] = mapped_column(String(255))
    role: Mapped[str] = mapped_column(String(32), index=True)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
    created_at: Mapped[object] = mapped_column(DateTime(timezone=True), server_default=func.now())


class Diagnosis(Base):
    __tablename__ = "diagnoses"

    id: Mapped[str] = mapped_column(Uuid, primary_key=True)
    image_id: Mapped[str] = mapped_column(String(255), index=True)
    crop_type: Mapped[str | None] = mapped_column(String(100), nullable=True)
    model_version: Mapped[str] = mapped_column(String(100), index=True)
    predicted_code: Mapped[str | None] = mapped_column(String(100), nullable=True)
    confidence: Mapped[float | None] = mapped_column(Float, nullable=True)
    human_review_required: Mapped[bool] = mapped_column(Boolean, default=True)
    created_at: Mapped[object] = mapped_column(DateTime(timezone=True), server_default=func.now())


class ExpertReview(Base):
    __tablename__ = "expert_reviews"

    id: Mapped[str] = mapped_column(Uuid, primary_key=True)
    diagnosis_id: Mapped[str] = mapped_column(ForeignKey("diagnoses.id"), index=True)
    reviewer_id: Mapped[str] = mapped_column(ForeignKey("users.id"), index=True)
    decision: Mapped[str] = mapped_column(String(32))
    comments: Mapped[str | None] = mapped_column(Text, nullable=True)
    created_at: Mapped[object] = mapped_column(DateTime(timezone=True), server_default=func.now())


class Feedback(Base):
    __tablename__ = "feedback"

    id: Mapped[str] = mapped_column(Uuid, primary_key=True)
    diagnosis_id: Mapped[str] = mapped_column(ForeignKey("diagnoses.id"), index=True)
    feedback_type: Mapped[str] = mapped_column(String(32), index=True)
    correct_code: Mapped[str | None] = mapped_column(String(100), nullable=True)
    comments: Mapped[str] = mapped_column(Text, nullable=False, default="")
    status: Mapped[str] = mapped_column(String(32), index=True, default="pending")
    submitted_by: Mapped[str | None] = mapped_column(ForeignKey("users.id", ondelete="SET NULL"), index=True, nullable=True)
    reviewed_by: Mapped[str | None] = mapped_column(ForeignKey("users.id", ondelete="SET NULL"), nullable=True)
    reviewed_at: Mapped[object | None] = mapped_column(DateTime(timezone=True), nullable=True)
    review_comments: Mapped[str | None] = mapped_column(Text, nullable=True)
    created_at: Mapped[object] = mapped_column(DateTime(timezone=True), server_default=func.now())
    updated_at: Mapped[object] = mapped_column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())


class TrainingRun(Base):
    __tablename__ = "training_runs"

    id: Mapped[str] = mapped_column(Uuid, primary_key=True)
    status: Mapped[str] = mapped_column(String(32), index=True, default="curated-awaiting-training")
    created_by: Mapped[str] = mapped_column(ForeignKey("users.id", ondelete="RESTRICT"))
    feedback_count: Mapped[int] = mapped_column(Integer, nullable=False)
    manifest: Mapped[dict] = mapped_column(JSON, nullable=False)
    artifact_uri: Mapped[str | None] = mapped_column(String(1024), nullable=True)
    evaluation: Mapped[dict | None] = mapped_column(JSON, nullable=True)
    created_at: Mapped[object] = mapped_column(DateTime(timezone=True), server_default=func.now())


class VettingRecord(Base):
    __tablename__ = "vetting_records"

    id: Mapped[str] = mapped_column(Uuid, primary_key=True)
    diagnosis_code: Mapped[str] = mapped_column(String(100), unique=True, index=True)
    status: Mapped[str] = mapped_column(String(32), default="draft", index=True)
    first_reviewer_id: Mapped[str | None] = mapped_column(ForeignKey("users.id"), nullable=True)
    second_reviewer_id: Mapped[str | None] = mapped_column(ForeignKey("users.id"), nullable=True)
    released_by_id: Mapped[str | None] = mapped_column(ForeignKey("users.id"), nullable=True)
    reviewed_at: Mapped[object | None] = mapped_column(DateTime(timezone=True), nullable=True)


class Treatment(Base):
    __tablename__ = "treatments"

    id: Mapped[str] = mapped_column(Uuid, primary_key=True)
    diagnosis_code: Mapped[str] = mapped_column(String(100), index=True)
    name: Mapped[str] = mapped_column(String(255))
    active_ingredient: Mapped[str] = mapped_column(String(255))
    dosage: Mapped[str] = mapped_column(Text)
    application_method: Mapped[str] = mapped_column(Text)
    regulatory_region: Mapped[str] = mapped_column(String(100), index=True)
    withdrawal_period: Mapped[str | None] = mapped_column(String(255), nullable=True)
    safety_warnings: Mapped[str] = mapped_column(Text)
    vetting_status: Mapped[str] = mapped_column(String(32), default="draft", index=True)


class ModelVersion(Base):
    __tablename__ = "model_versions"

    id: Mapped[str] = mapped_column(Uuid, primary_key=True)
    name: Mapped[str] = mapped_column(String(100), index=True)
    version: Mapped[str] = mapped_column(String(100), unique=True)
    artifact_uri: Mapped[str] = mapped_column(String(1024))
    dataset_version: Mapped[str] = mapped_column(String(100))
    status: Mapped[str] = mapped_column(String(32), default="candidate", index=True)
    accuracy: Mapped[float | None] = mapped_column(Float, nullable=True)
    calibration_score: Mapped[float | None] = mapped_column(Float, nullable=True)
    created_at: Mapped[object] = mapped_column(DateTime(timezone=True), server_default=func.now())


class AuditEvent(Base):
    __tablename__ = "audit_events"

    id: Mapped[str] = mapped_column(Uuid, primary_key=True)
    actor_id: Mapped[str | None] = mapped_column(ForeignKey("users.id"), nullable=True)
    action: Mapped[str] = mapped_column(String(100), index=True)
    entity_type: Mapped[str] = mapped_column(String(100), index=True)
    entity_id: Mapped[str] = mapped_column(String(255), index=True)
    details: Mapped[str | None] = mapped_column(Text, nullable=True)
    created_at: Mapped[object] = mapped_column(DateTime(timezone=True), server_default=func.now())
