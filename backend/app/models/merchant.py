from app.extensions import db
from flask_login import UserMixin

class Merchant(UserMixin, db.Model):

    __tablename__ = "merchants"
    
    id = db.Column(db.BigInteger, primary_key=True)

    business_name = db.Column(
        db.String(150),
        nullable=False
    )

    email = db.Column(
        db.String(255),
        nullable=False,
        unique=True
    )

    password_hash = db.Column(
        db.String(255),
        nullable=False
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

    payments = db.relationship(
        "Payment",
        back_populates="merchant"
    )

    def __repr__(self):
        return f"<Merchant {self.email}>"