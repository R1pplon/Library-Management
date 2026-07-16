from app.extensions import db

class AuditLog(db.Model):
    __tablename__ = 'audit_log'

    id = db.Column(db.BigInteger, primary_key=True)
    username = db.Column(db.String(50))
    operation_type = db.Column(db.String(50))
    operation_time = db.Column(db.DateTime)
    operator = db.Column(db.String(50))
    event_info = db.Column(db.Text)
