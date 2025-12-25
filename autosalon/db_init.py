from app import app
from models import db, Wand, Customer, Sale

with app.app_context():
    db.create_all()
    # добавим примеры данных, если таблицы пусты
    if not Wand.query.first():
        w1 = Wand(wood='Holly', core='Phoenix feather', length=11, price=100.0)
        w2 = Wand(wood='Vine', core='Dragon heartstring', length=12, price=150.0)
        db.session.add_all([w1,w2])
    if not Customer.query.first():
        cust1 = Customer(name='Гарри Поттер', phone='+7 900 111 22 33')
        cust2 = Customer(name='Гермиона Грейнджер', phone='+7 900 444 55 66')
        db.session.add_all([cust1,cust2])
    db.session.commit()
    if not Sale.query.first():
        sale = Sale(wand_id=1, customer_id=1, price=100.0)
        db.session.add(sale)
        db.session.commit()
    print('DB initialized and sample data inserted.')
