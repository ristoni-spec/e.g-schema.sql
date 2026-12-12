# routes.py (or add to app.py)
from flask import jsonify, request
from werkzeug.security import generate_password_hash
from app import app, db
from models import User, Category, Product, Order, OrderItem
from sqlalchemy.exc import IntegrityError

def init_routes(app):
    @app.route("/", methods=["GET"])
    def health_check():
        return jsonify({"status": "ok"}), 200

  # ==================== USERS ====================
    @app.route("/users", methods=["GET"])
    def get_users():
        users = User.query.all()
        return jsonify({"data": [u.to_dict() for u in users]}), 200

    @app.route("/users/<int:user_id>", methods=["GET"])
    def get_user(user_id):
        user = User.query.get(user_id)
        if not user:
            return jsonify({"error": "User Not Found"}), 404
        return jsonify({"data": user.to_dict()}), 200

    @app.route("/users", methods=["POST"])
    def create_user():
        data = request.get_json() or {}
        if not all(k in data for k in ("full_name", "email", "password")):
            return jsonify({"error": "full_name, email, and password are required"}), 400

        user = User(
            full_name=data["full_name"],
            email=data["email"],
            password_hash=generate_password_hash(data["password"]),
            phone=data.get("phone"),
            role=data.get("role", "customer"),
        )
        db.session.add(user)
        db.session.commit()
        return jsonify({"message": "User created succesfully", "data": user.to_dict()}), 201

    @app.route("/users/<int:user_id>/role", methods=["PUT"])
    def update_user_role(user_id):
        user = User.query.get(user_id)
        if not user:
            return jsonify({"error": "User Not Found"}), 404

        data = request.get_json() or {}
        if "role" not in data:
            return jsonify({"error": "Field role is required"}), 400

        user.role = data["role"]
        db.session.commit()
        return jsonify({"message": "Role user updated", "data": user.to_dict()}), 200

   # ==================== PRODUCTS ====================
   # GET all products
@app.route('/products', methods=['GET'])
def get_products():
    # TODO: Query all products, return as JSON list
    products = Product.query.all()
    return jsonify([product.to_dict() for product in products]), 200

# POST — create a product
@app.route('/products', methods=['POST'])
def create_product():
    data = request.get_json()
    # TODO: Create a Product instance from 'data', add to session, commit, return 201
    product = Product(
        name = data.get('name'),
        sku = data.get('sku'),
        price = data.get('price'),
        in_stock = data.get('in_stock'),
    )
    db.session.add(product)
    db.session.commit()
    return jsonify({
        "message":"product is added",
        "product": product.to_dict()
        }), 201

# GET one product by ID
@app.route('/products/<int:product_id>', methods=['GET'])
def get_product(product_id):
    # TODO: Fetch product by ID; return 404 if not found
    product = Product.query.get(product_id)
    if product:
        return jsonify(product.to_dict()), 200
    else:
        return jsonify({"error":"product not found"}), 404


# PUT — update a product
@app.route('/products/<int:product_id>', methods=['PUT'])
def update_product(product_id):
    data = request.get_json()
    # TODO: Fetch product, update fields from data, commit, return updated product
    product = Product.query.get(product_id)
    if not product:
         return jsonify({"error":"product not found"}), 404         

    # update fields
    if 'name' in data:
        product.name = data['name']
    if 'sku' in data:
        product.sku = data['sku']
    if 'price' in data:
        product.price = data['price']
    if 'in_stock' in data:
        product.in_stock = data['in_stock']

    db.session.commit()
    return jsonify({
            "message":"product is updated",
            "product": product.to_dict()
            }), 200
    
    





  
