from app.extensions import db

class BookCollect(db.Model):
    __tablename__ = 'book_collect'

    id = db.Column(db.BigInteger, primary_key=True)
    user_id = db.Column(db.BigInteger, db.ForeignKey('user.id'))
    book_id = db.Column(db.BigInteger, db.ForeignKey('book.id'))
    collect_time = db.Column(db.DateTime)

    # 关系定义
    user = db.relationship('User', backref='collects')
