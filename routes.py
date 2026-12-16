# routes.py (or add to app.py)
from flask import jsonify, request
from werkzeug.security import generate_password_hash
#from app import app, db
from models import User, Category, Product, Order, OrderItem
from sqlalchemy.exc import IntegrityError
from extensions import db  # import the db instance from extensions.py


def init_routes(app):
    @app.route("/", methods=["GET"])
    def health_check():
        return jsonify({"status": "ok", "message": "Revo_shop API aktif"}), 200

    # ==================== USERS ====================
    @app.route("/users", methods=["GET"])
    def get_users():
        users = User.query.all()
        return jsonify({"data": [u.to_dict() for u in users]}), 200

    @app.route("/users/<int:user_id>", methods=["GET"])
    def get_user(user_id):
        user = User.query.get(user_id)
        if not user:
            return jsonify({"error": "User tidak ditemukan"}), 404
        return jsonify({"data": user.to_dict()}), 200

    @app.route("/users", methods=["POST"])
    def create_user():
        data = request.get_json() or {}
        if not all(k in data for k in ("username", "email", "password")):
            return jsonify({"error": "username, email, dan password wajib diisi"}), 400

        user = User(
            username=data["username"],
            email=data["email"],
            password_hash=generate_password_hash(data["password"]),
            phone=data.get("phone"),
            role=data.get("role", "customer"),
        )
        db.session.add(user)
        db.session.commit()
        return jsonify({"message": "User berhasil dibuat", "data": user.to_dict()}), 201

    @app.route("/users/<int:user_id>/role", methods=["PUT"])
    def update_user_role(user_id):
        user = User.query.get(user_id)
        if not user:
            return jsonify({"error": "User tidak ditemukan"}), 404

        data = request.get_json() or {}
        if "role" not in data:
            return jsonify({"error": "Field role wajib diisi"}), 400

        user.role = data["role"]
        db.session.commit()
        return jsonify({"message": "Role user berhasil diupdate", "data": user.to_dict()}), 200

    @app.route("/users/<int:user_id>", methods=["DELETE"])
    def delete_user(user_id):
        user = User.query.get(user_id)
        if not user:
            return jsonify({"error": "User tidak ditemukan"}), 404

        db.session.delete(user)
        db.session.commit()
        return jsonify({"message": "User berhasil dihapus"}), 200

    # ==================== CATEGORIES ====================
    @app.route("/categories", methods=["GET"])
    def get_categories():
        categories = Category.query.all()
        return jsonify({"data": [c.to_dict() for c in categories]}), 200

    @app.route("/categories", methods=["POST"])
    def create_category():
        data = request.get_json() or {}
        if not all(k in data for k in ("name", "slug")):
            return jsonify({"error": "name dan slug wajib diisi"}), 400

        category = Category(
            name=data["name"],
            slug=data["slug"],
            description=data.get("description"),
        )
        db.session.add(category)  
        db.session.commit()
        return jsonify({"message": "Category berhasil dibuat", "data": category.to_dict()}), 201

    # ==================== PRODUCTS ====================
    @app.route("/products", methods=["GET"])
    def get_products():
        products = Product.query.all()
        return jsonify({"data": [p.to_dict() for p in products]}), 200

    @app.route("/products", methods=["POST"])
    def create_product():
        data = request.get_json() or {}
        if not all(k in data for k in ("category_id", "name", "sku", "price")):
            return jsonify({"error": "category_id, name, sku, dan price wajib diisi"}), 400

        product = Product(
            category_id=data["category_id"],
            name=data["name"],
            sku=data["sku"],
            description=data.get("description"),
            price=data["price"],
            stock_quantity=data.get("stock_quantity", 0),
            is_active=data.get("is_active", True),
        )
        db.session.add(product)
        db.session.commit()
        return jsonify({"message": "Product berhasil dibuat", "data": product.to_dict()}), 201

    # ==================== ORDERS ====================
    @app.route("/orders", methods=["GET"])
    def get_orders():
        orders = Order.query.all()
        return jsonify({"data": [o.to_dict() for o in orders]}), 200

    @app.route("/orders", methods=["POST"])
    def create_order():
        data = request.get_json() or {}
        if "user_id" not in data or not data.get("items"):
            return jsonify({"error": "user_id dan items wajib diisi"}), 400

        order = Order(
            user_id=data["user_id"],
            status=data.get("status", "pending"),
            payment_method=data.get("payment_method"),
            total_amount=0,
        )
        db.session.add(order)
        db.session.flush()

        total = 0
        for item in data["items"]:
            product = Product.query.get(item["product_id"])
            if not product:
                db.session.rollback()
                return jsonify({"error": f"Product ID {item['product_id']} tidak ditemukan"}), 404

            qty = item["quantity"]
            unit_price = product.price
            total += unit_price * qty

            order_item = OrderItem(
                order_id=order.id,
                product_id=product.id,
                quantity=qty,
                unit_price=unit_price,
            )
            db.session.add(order_item)

        order.total_amount = total
        db.session.commit()
        return jsonify({"message": "Order berhasil dibuat", "data": order.to_dict()}), 201

        
