from app.extensions import db

book_author = db.Table(
    'book_author',
    db.Column('book_id', db.BigInteger, db.ForeignKey('book.id'), primary_key=True),
    db.Column('author_id', db.BigInteger, db.ForeignKey('author.id'), primary_key=True)
)


class Book(db.Model):
    __tablename__ = 'book'

    id = db.Column(db.BigInteger, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    cover_url = db.Column(db.String(255))
    isbn = db.Column(db.String(50), unique=True)

    publisher_id = db.Column(db.BigInteger, db.ForeignKey('publisher.id'))
    category_id = db.Column(db.BigInteger, db.ForeignKey('category.id'))

    price = db.Column(db.Numeric(10, 2))
    score = db.Column(db.Numeric(3, 1))
    status = db.Column(db.SmallInteger, comment='0未借出 1已借出 2挂失')
    create_time = db.Column(db.DateTime)

    # 关系定义
    publisher = db.relationship('Publisher', backref='books')
    category = db.relationship('Category', backref='books')
    authors = db.relationship('Author', secondary=book_author, backref='books')
    borrow_records = db.relationship('BorrowRecord', backref='book')
    collects = db.relationship('BookCollect', backref='book')

