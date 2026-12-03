from flask import Blueprint, request, jsonify
from werkzeug.security import generate_password_hash
from sqlalchemy.exc import IntegrityError

from app.extensions import db
from app.models import Merchant

from flask_login import (
    login_user,
    logout_user,
    login_required,
    current_user
)

from werkzeug.security import (
    generate_password_hash,
    check_password_hash,
)


auth_bp = Blueprint(
    "auth",
    __name__,
    url_prefix="/api/auth"
)


@auth_bp.route("/register", methods=["POST"])
def register():

    # 1. Ensure the request contains JSON
    if not request.is_json:
        return jsonify({
            "error": "Request must contain JSON"
        }), 400

    data = request.get_json()

    if not isinstance(data, dict):
        return jsonify({
            "error": "Invalid request body"
        }), 400

    # 2. Extract merchant information
    business_name = data.get("business_name")
    email = data.get("email")
    password = data.get("password")

    # 3. Validate input types
    if not all(
        isinstance(value, str)
        for value in (business_name, email, password)
    ):
        return jsonify({
            "error": "Business name, email and password are required"
        }), 400

    business_name = business_name.strip()
    email = email.strip().lower()

    # 4. Validate input values
    if not business_name or not email or not password:
        return jsonify({
            "error": "All fields are required"
        }), 400

    if len(business_name) > 150:
        return jsonify({
            "error": "Business name must not exceed 150 characters"
        }), 400

    if len(email) > 255 or "@" not in email:
        return jsonify({
            "error": "Invalid email address"
        }), 400

    if len(password) < 12 or len(password) > 128:
        return jsonify({
            "error": "Password must be between 12 and 128 characters"
        }), 400

    # 5. Check whether the email is already registered
    existing_merchant = db.session.execute(
        db.select(Merchant).filter_by(email=email)
    ).scalar_one_or_none()

    if existing_merchant:
        return jsonify({
            "error": "Email address is already registered"
        }), 409

    # 6. Hash the password
    password_hash = generate_password_hash(password)

    # 7. Create the merchant
    merchant = Merchant(
        business_name=business_name,
        email=email,
        password_hash=password_hash
    )

    try:
        db.session.add(merchant)
        db.session.commit()

    except IntegrityError:
        db.session.rollback()

        return jsonify({
            "error": "Could not register merchant. Check the submitted details."
        }), 409

    # 8. Return a successful response
    return jsonify({
        "message": "Merchant registered successfully",
        "merchant": {
            "id": merchant.id,
            "business_name": merchant.business_name,
            "email": merchant.email
        }
    }), 201


@auth_bp.route("/login", methods=["POST"])
def login():

    if not request.is_json:
        return jsonify({
            "error": "Request must contain JSON"
        }), 400

    data = request.get_json()

    if not isinstance(data, dict):
        return jsonify({
            "error": "Invalid request body"
        }), 400

    email = data.get("email")
    password = data.get("password")

    if not isinstance(email, str) or not isinstance(password, str):
        return jsonify({
            "error": "Email and password are required"
        }), 400

    email = email.strip().lower()

    if not email or not password:
        return jsonify({
            "error": "Email and password are required"
        }), 400

    merchant = db.session.execute(
        db.select(Merchant).filter_by(email=email)
    ).scalar_one_or_none()

    if merchant is None or not check_password_hash(
        merchant.password_hash, password
    ):
        return jsonify({
            "error": "Invalid email or password"
        }), 401

    login_user(merchant)

    return jsonify({
        "message": "Login successful",
        "merchant": {
            "id": merchant.id,
            "business_name": merchant.business_name,
            "email": merchant.email
        }
    }), 200


@auth_bp.route("/logout", methods=["POST"])
@login_required
def logout():

    logout_user()

    return jsonify({
        "message": "Logout successful"
    }), 200

@auth_bp.route("/me", methods=["GET"])
@login_required
def get_current_merchant():

    return jsonify({
        "merchant": {
            "id": current_user.id,
            "business_name": current_user.business_name,
            "email": current_user.email
        }
    }), 200

