from datetime import datetime, timezone 
from database import db

class URL(db.Model):
    __tablename__ = "urls"
 
    id           = db.Column(db.Integer, primary_key=True)
    url          = db.Column(db.String, nullable=False)
    short_code   = db.Column(db.String(10), unique=True, nullable=False)
    access_count = db.Column(db.Integer, default=0, nullable=False)
    created_at   = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))
    updated_at   = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc),
                             onupdate=lambda: datetime.now(timezone.utc))
 
    def to_dict(self, include_stats=False):
        """Convert the model to a dictionary for JSON responses."""
        data = {
            "id":         str(self.id),
            "url":        self.url,
            "shortCode":  self.short_code,
            "createdAt":  self.created_at.isoformat() + "Z",
            "updatedAt":  self.updated_at.isoformat() + "Z",
        }
        if include_stats:
            data["accessCount"] = self.access_count
        return data