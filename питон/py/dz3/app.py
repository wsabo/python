#app.py
import sys
sys.path.append(r'C:\Users\diana\AppData\Local\Python\pythoncore-3.14-64\Lib\site-packages')

from flask_bcrypt import generate_password_hash, check_password_hash
from flask import Flask, jsonify, request, session

app = Flask(__name__)
app.secret_key = 'cheie_secreta_unic_si_securizata'
app.config['SECRET_KEY'] = 'your_secret_key'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///store.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

from models import db, Product, User, ShoppingCart

db.init_app(app)

with app.app_context():
    db.create_all()

@app.route('/products', methods=['GET'])
def get_products():
    products = Product.query.all()
    output = []
    for product in products:
        product_data = {
            'id': product.id,
            'name': product.name,
            'description': product.description,
            'price': product.price,
            'quantity': product.quantity
        }
        output.append(product_data)
    return jsonify({'products': output})

@app.route('/products', methods=['POST'])
def add_product():
    data = request.json
    new_product = Product(name=data['name'], description=data['description'], price=data['price'], quantity=data['quantity'])
    db.session.add(new_product)
    db.session.commit()
    return jsonify({'message': 'Product added successfully'})

@app.route('/products/<int:id>', methods=['PUT'])
def update_product(id):
    product = Product.query.get_or_404(id)
    data = request.json
    product.name = data['name']
    product.description = data['description']
    product.price = data['price']
    product.quantity = data['quantity']
    db.session.commit()
    return jsonify({'message': 'Product updated successfully'})

@app.route('/products/<int:id>', methods=['DELETE'])
def delete_product(id):
    product = Product.query.get_or_404(id)
    db.session.delete(product)
    db.session.commit()
    return jsonify({'message': 'Product deleted successfully'})

@app.route('/register', methods=['POST'])
def register():
    data = request.json
    hashed_password = generate_password_hash(data['password'])
    new_user = User(username=data['username'], password=hashed_password, role=data['role'])
    db.session.add(new_user)
    db.session.commit()
    return jsonify({'message': 'User created successfully'})

@app.route('/login', methods=['POST'])
def login():
    data = request.json
    user = User.query.filter_by(username=data['username']).first()
    if user and check_password_hash(user.password, data['password']):
        session['logged_in'] = True
        session['user_id'] = user.id
        session['role'] = user.role  # Adaugă rolul utilizatorului în sesiune
        return jsonify({'message': 'Logged in successfully'})
    else:
        return jsonify({'message': 'Invalid username or password'})

@app.route('/logout')
def logout():
    session.pop('logged_in', None)
    session.pop('user_id', None)
    return jsonify({'message': 'Logged out successfully'})

@app.route('/cart', methods=['GET'])
def view_cart():
    if 'logged_in' not in session:
        return jsonify({'message': 'Unauthorized access'}), 401
    user_id = session['user_id']
    cart_items = ShoppingCart.query.filter_by(user_id=user_id).all()
    output = []
    for item in cart_items:
        product = Product.query.get(item.product_id)
        item_data = {
            'product_id': item.product_id,
            'name': product.name,
            'price': product.price,
            'quantity': item.quantity
        }
        output.append(item_data)
    return jsonify({'cart_items': output})

@app.route('/cart', methods=['POST'])
def add_to_cart():
    if 'logged_in' not in session or not session['logged_in']:
        return jsonify({'message': 'Unauthorized access'}), 401
    data = request.json
    user_id = session['user_id']
    new_cart_item = ShoppingCart(product_id=data['product_id'], user_id=user_id, quantity=data['quantity'])
    db.session.add(new_cart_item)
    db.session.commit()
    return jsonify({'message': 'Item added to cart successfully'})

@app.route('/cart/<int:product_id>', methods=['DELETE'])
def remove_from_cart(product_id):
    if 'logged_in' not in session or not session['logged_in']:
        return jsonify({'message': 'Unauthorized access'}), 401
    user_id = session['user_id']
    cart_item = ShoppingCart.query.filter_by(user_id=user_id, product_id=product_id).first()
    if cart_item:
        db.session.delete(cart_item)
        db.session.commit()
        return jsonify({'message': 'Item removed from cart successfully'})
    else:
        return jsonify({'message': 'Item not found in cart'}), 404

@app.route('/status', methods=['GET'])
def status():
    if 'logged_in' in session and session['logged_in']:
        return jsonify({'logged_in': True, 'user_id': session['user_id']})
    else:
        return jsonify({'logged_in': False})

if __name__ == '__main__':
    app.run(debug=True)


#models.py

from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Product(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    description = db.Column(db.String(255), nullable=False)
    price = db.Column(db.Float, nullable=False)
    quantity = db.Column(db.Integer, nullable=False)

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(100), nullable=False, unique=True)
    password = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(20), nullable=False)

class ShoppingCart(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    product_id = db.Column(db.Integer, db.ForeignKey('product.id'), nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    quantity = db.Column(db.Integer, nullable=False)
