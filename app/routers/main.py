from flask import Blueprint, jsonify

main_bp = Blueprint("main", __name__)


@main_bp.get("/")
def home():
    return jsonify(
        message="Welcome to the Notes App!",
        application="Tiny Flask Notes API"
    )


@main_bp.get("/health")
def health():
    return jsonify(status="ok")