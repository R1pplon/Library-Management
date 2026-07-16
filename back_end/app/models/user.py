from app.extensions import db


user_role = db.Table(
    'user_role',
    db.Column('user_id', db.BigInteger, db.ForeignKey('user.id'), primary_key=True),
    db.Column('role_id', db.BigInteger, db.ForeignKey('role.id'), primary_key=True)
)

class User(db.Model):
    __tablename__ = 'user'

    id = db.Column(db.BigInteger, primary_key=True)
    username = db.Column(db.String(50), nullable=False, unique=True)
    password = db.Column(db.String(255), nullable=False)
    email = db.Column(db.String(100))
    status = db.Column(db.SmallInteger, default=1)
    description = db.Column(db.String(255))
    register_time = db.Column(db.DateTime)
    last_login_time = db.Column(db.DateTime)

    roles = db.relationship('Role', secondary=user_role, backref='users')

