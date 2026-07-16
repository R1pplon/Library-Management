from datetime import datetime
from app.extensions import db

class Publisher(db.Model):
    __tablename__ = 'publisher'

    id = db.Column(db.BigInteger, primary_key=True)
    name = db.Column(db.String(100), nullable=False, unique=True)
    create_time = db.Column(db.DateTime, default=datetime.utcnow)
