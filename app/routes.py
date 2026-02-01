from flask import Blueprint, request, jsonify, render_template
from .models import Note
from .extensions import db
from datetime import datetime

notes_bp = Blueprint("notes", __name__, url_prefix="/notes")

@notes_bp.get("/dashboard")
def open_page():
    return render_template("index.html")

@notes_bp.get("")
def get_notes():
    query = Note.query
    data = request.args
    
    tags = data.get("tags")
    if tags:
        query = query.filter(Note.tags.contains(tags))
        
    created_after = data.get("created_after")
    if created_after:
        try:
            dt = datetime.fromisoformat(created_after)
            query = query.filter(Note.created_at >= dt)
        except ValueError:
            return jsonify({
                "error": "Invalid created_after format"
            }), 400
        
    due_before = data.get("due_before")
    if due_before:
        try:
            dt = datetime.fromisoformat(due_before)
            query = query.filter(Note.due_to <= dt)
        except ValueError:
            return jsonify({
                "error": "Invalid due_before format"
            }), 400
            
    completed = data.get("completed")
    if completed is not None:
        if completed.lower() in ["true", "1"]:
            query = query.filter(Note.completed == True)
        elif completed.lower() in ["false", "0"]:
            query = query.filter(Note.completed == False)
        
        
    limit = int(data.get("limit", 10))
    offset = int(data.get("offset", 0))
    notes = query.offset(offset).limit(limit).all()
    
    results = []
    for note in notes:
        results.append({
            "id": note.id,
            "title": note.title,
            "body": note.body,
            "tags": note.tags,
            "created_at": note.created_at.isoformat() if note.created_at else None,
            "due_to": note.due_to.isoformat() if note.due_to else None,
            "completed": note.completed
        })
        
    return jsonify(results), 200
    
@notes_bp.post("")
def create_note():
    data = request.get_json()
    
    note = Note(
        title=data.get("title", ""),
        body=data.get("body", ""),
        tags=data.get("tags", []),
        created_at=datetime.fromisoformat(data.get("created_at")) if data.get("created_at") else None,
        due_to=datetime.fromisoformat(data.get("due_to")) if data.get("due_to") else None
    )
    
    db.session.add(note)
    db.session.commit()
    
    return jsonify({
        "message": "success"
    }), 201
    
@notes_bp.get("/<int:note_id>")
def get_note(note_id):
    note = Note.query.get_or_404(note_id)
    
    return jsonify({
        "id": note.id,
        "title": note.title,
        "body": note.body,
        "tags": note.tags,
        "created_at": note.created_at.isoformat() if note.created_at else None,
        "due_to": note.due_to.isoformat() if note.due_to else None,
        "completed": note.completed
    })
    
@notes_bp.delete("/<int:note_id>")
def delete_note(note_id):
    note = Note.query.get_or_404(note_id)
    
    db.session.delete(note)
    db.session.commit()
    
    return jsonify({
        "message": "deleted"
    }), 204
    
@notes_bp.put("/<int:note_id>")
def edit_note(note_id):
    note = Note.query.get_or_404(note_id)
    data = request.get_json()
    
    title = data.get("title")
    body = data.get("body")
    tags = data.get("tags")
    created_at = data.get("created_at")
    due_to = data.get("due_to")
    completed = data.get("completed")
    
    if title:
        note.title = title
    if body:
        note.body = body
    if tags:
        note.tags = tags
    if created_at:
        note.created_at = datetime.fromisoformat(created_at)
    if due_to:
        note.due_to = datetime.fromisoformat(due_to)
    if completed is not None:
        note.completed = bool(completed)
        
    db.session.commit()
        
    return jsonify({
        "message": "changed"
    }), 200
    
