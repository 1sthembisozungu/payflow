from app.extensions import db


class WebhookEvent(db.Model):
    __tablename__ = "webhook_events"

    id = db.Column(db.BigInteger, primary_key=True)

    payment_id = db.Column(
        db.BigInteger,
        db.ForeignKey("payments.id", ondelete="SET NULL"),
        nullable=True,
        index=True
    )

    provider = db.Column(
        db.String(30),
        nullable=False,
        default="paystack"
    )

    event_key = db.Column(
        db.String(255),
        nullable=False
    )

    event_type = db.Column(
        db.String(100),
        nullable=False
    )

    processing_status = db.Column(
        db.String(20),
        nullable=False,
        default="received"
    )

    received_at = db.Column(
        db.DateTime(timezone=True),
        server_default=db.func.now(),
        nullable=False
    )

    processed_at = db.Column(
        db.DateTime(timezone=True),
        nullable=True
    )

    payment = db.relationship(
        "Payment",
        back_populates="webhook_events"
    )

    __table_args__ = (
        db.UniqueConstraint(
            "provider",
            "event_key",
            name="uq_provider_event"
        ),
        db.CheckConstraint(
            "processing_status IN ('received', 'processing', 'processed', 'failed')",
            name="ck_webhook_valid_processing_status"
        ),
    )

    def __repr__(self):
        return f"<WebhookEvent {self.event_type}>"