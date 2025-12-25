from flask import Flask, render_template, request, redirect, url_for, jsonify
from flask_sqlalchemy import SQLAlchemy
from models import db, Wand, Customer, Sale

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///autosalon.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db.init_app(app)

@app.route('/')
def index():
    wands = Wand.query.all()
    customers = Customer.query.all()
    sales = Sale.query.all()
    return render_template('index.html', wands=wands, customers=customers, sales=sales)

@app.route('/wands', methods=['GET','POST'])
def wands_view():
    if request.method == 'POST':
        data = request.form
        wand = Wand(wood=data.get('wood'), core=data.get('core'), length=int(data.get('length')), price=float(data.get('price')))
        db.session.add(wand)
        db.session.commit()
        return redirect(url_for('wands_view'))
    wands = Wand.query.all()
    return render_template('wands.html', wands=wands)

@app.route('/api/wands', methods=['GET','POST'])
def api_wands():
    if request.method == 'POST':
        payload = request.get_json()
        wand = Wand(wood=payload['wood'], core=payload['core'], length=payload.get('length'), price=payload['price'])
        db.session.add(wand)
        db.session.commit()
        return jsonify({'id': wand.id}), 201
    wands = Wand.query.all()
    return jsonify([{'id':w.id,'wood':w.wood,'core':w.core,'length':w.length,'price':w.price} for w in wands])


@app.route('/customers', methods=['GET','POST'])
def customers_view():
    if request.method == 'POST':
        data = request.form
        cust = Customer(name=data.get('name'), phone=data.get('phone'))
        db.session.add(cust)
        db.session.commit()
        return redirect(url_for('customers_view'))
    customers = Customer.query.all()
    return render_template('customers.html', customers=customers)


@app.route('/api/customers', methods=['GET','POST'])
def api_customers():
    if request.method == 'POST':
        payload = request.get_json()
        cust = Customer(name=payload['name'], phone=payload.get('phone'))
        db.session.add(cust)
        db.session.commit()
        return jsonify({'id': cust.id}), 201
    customers = Customer.query.all()
    return jsonify([{'id':c.id,'name':c.name,'phone':c.phone} for c in customers])


@app.route('/sales', methods=['GET','POST'])
def sales_view():
    if request.method == 'POST':
        data = request.form
        sale = Sale(wand_id=int(data.get('wand_id')), customer_id=int(data.get('customer_id')), price=float(data.get('price')))
        db.session.add(sale)
        db.session.commit()
        return redirect(url_for('sales_view'))
    sales = Sale.query.all()
    wands = Wand.query.all()
    customers = Customer.query.all()
    return render_template('sales.html', sales=sales, wands=wands, customers=customers)


@app.route('/api/sales', methods=['GET','POST'])
def api_sales():
    if request.method == 'POST':
        payload = request.get_json()
        sale = Sale(wand_id=payload['wand_id'], customer_id=payload['customer_id'], price=payload['price'])
        db.session.add(sale)
        db.session.commit()
        return jsonify({'id': sale.id}), 201
    sales = Sale.query.all()
    return jsonify([{'id':s.id,'wand_id':s.wand_id,'customer_id':s.customer_id,'price':s.price} for s in sales])

if __name__ == '__main__':
    app.run(debug=True)
