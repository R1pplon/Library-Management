from app.extensions import db

class Role(db.Model):
    __tablename__ = 'role'

    id = db.Column(db.BigInteger, primary_key=True)
    role_name = db.Column(db.String(50), nullable=False, unique=True)
    role_desc = db.Column(db.String(100))
    
    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "role_name": self.role_name,
            "role_desc": self.role_desc
        }
