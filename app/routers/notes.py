from flask import Blueprint, jsonify, request

from app.services.notes_service import (
    create_note,
    get_all_notes,
    get_note_by_id,
    update_note,
)

notes_bp = Blueprint("notes", __name__)


@notes_bp.get("/notes")
def list_notes():
    """Retrieve all notes."""

    notes = get_all_notes()

    return jsonify(notes), 200


@notes_bp.post("/notes")
def add_note():
    """Create a new note."""

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify(error="Request body must be valid JSON."), 400

    content = data.get("content")

    if not isinstance(content, str) or not content.strip():
        return jsonify(error="Content is required."), 400

    note = create_note(content.strip())

    return jsonify(note), 201


@notes_bp.get("/notes/<int:note_id>")
def get_note(note_id):
    """Retrieve a single note by its ID."""

    note = get_note_by_id(note_id)

    if note is None:
        return jsonify(error="Note not found."), 404

    return jsonify(note), 200

@notes_bp.put("/notes/<int:note_id>")
def edit_note(note_id):
    """Update an existing note."""

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify(error="Request body must be valid JSON."), 400

    content = data.get("content")

    if not isinstance(content, str) or not content.strip():
        return jsonify(error="Content is required."), 400

    note = update_note(note_id, content.strip())

    if note is None:
        return jsonify(error="Note not found."), 404

    return jsonify(note), 200