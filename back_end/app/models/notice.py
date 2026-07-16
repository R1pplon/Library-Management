from app.extensions import db

class Notice(db.Model):
    __tablename__ = 'notice'

    id = db.Column(db.BigInteger, primary_key=True)
    title = db.Column(db.String(200))
    content = db.Column(db.Text)
    create_time = db.Column(db.DateTime)
