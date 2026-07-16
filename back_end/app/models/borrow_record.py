from app.extensions import db

class BorrowRecord(db.Model):
    __tablename__ = 'borrow_record'

    id = db.Column(db.BigInteger, primary_key=True)
    user_id = db.Column(db.BigInteger, db.ForeignKey('user.id'))
    book_id = db.Column(db.BigInteger, db.ForeignKey('book.id'))

    borrow_time = db.Column(db.DateTime)
    due_time = db.Column(db.DateTime)
    return_time = db.Column(db.DateTime)

    status = db.Column(db.SmallInteger, comment='0未到期 1逾期 2已归还')

    # 关系定义
    user = db.relationship('User', backref='borrow_records')
