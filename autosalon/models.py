from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Wand(db.Model):
    __tablename__ = 'wands'
    id = db.Column(db.Integer, primary_key=True)
    wood = db.Column(db.String(64), nullable=False)
    core = db.Column(db.String(64), nullable=False)
    length = db.Column(db.Integer, nullable=True)
    price = db.Column(db.Float, nullable=False)

class Customer(db.Model):
    __tablename__ = 'customers'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(128), nullable=False)
    phone = db.Column(db.String(32), nullable=True)

class Sale(db.Model):
    __tablename__ = 'sales'
    id = db.Column(db.Integer, primary_key=True)
    wand_id = db.Column(db.Integer, db.ForeignKey('wands.id'), nullable=False)
    customer_id = db.Column(db.Integer, db.ForeignKey('customers.id'), nullable=False)
    price = db.Column(db.Float, nullable=False)

    wand = db.relationship('Wand')
    customer = db.relationship('Customer')
