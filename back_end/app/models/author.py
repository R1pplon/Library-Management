from app.extensions import db

class Author(db.Model):
    __tablename__ = 'author'

    id = db.Column(db.BigInteger, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    description = db.Column(db.String(255))
