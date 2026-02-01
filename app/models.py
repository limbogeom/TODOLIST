from .extensions import db
from datetime import datetime
from sqlalchemy.dialects.postgresql import JSONB


class Note(db.Model):
    __tablename__ = "note"
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(150))
    body = db.Column(db.String(4000))
    tags = db.Column(JSONB, default=list)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    due_to = db.Column(db.DateTime)
    completed = db.Column(db.Boolean, default=False, nullable=False)