from app.extensions import db


class Payment(db.Model):
    __tablename__ = "payments"

    id = db.Column(db.BigInteger, primary_key=True)

    merchant_id = db.Column(
        db.BigInteger,
        db.ForeignKey("merchants.id"),
        nullable=False,
        index=True
    )

    reference = db.Column(
        db.String(100),
        nullable=False,
        unique=True
    )

    provider = db.Column(
        db.String(30),
        nullable=False,
        default="paystack"
    )

    provider_transaction_id = db.Column(
        db.String(150),
        nullable=True
    )

    amount_minor = db.Column(
        db.BigInteger,
        nullable=False
    )

    currency = db.Column(
        db.String(3),
        nullable=False,
        default="ZAR"
    )

    status = db.Column(
        db.String(20),
        nullable=False,
        default="pending"
    )

    checkout_url = db.Column(
        db.Text,
        nullable=True
    )

    created_at = db.Column(
        db.DateTime(timezone=True),
        server_default=db.func.now(),
        nullable=False
    )

    updated_at = db.Column(
        db.DateTime(timezone=True),
        server_default=db.func.now(),
        onupdate=db.func.now(),
        nullable=False
    )

    merchant = db.relationship(
        "Merchant",
        back_populates="payments"
    )

    webhook_events = db.relationship(
        "WebhookEvent",
        back_populates="payment"
    )

    __table_args__ = (
        db.CheckConstraint(
            "amount_minor > 0",
            name="ck_payments_amount_positive"
        ),
        db.CheckConstraint(
            "status IN ('pending', 'successful', 'failed', 'cancelled', 'expired')",
            name="ck_payments_valid_status"
        ),
        db.UniqueConstraint(
            "provider",
            "provider_transaction_id",
            name="uq_provider_transaction"
        ),
    )

    def __repr__(self):
        return f"<Payment {self.reference}>"