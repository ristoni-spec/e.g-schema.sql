# routes.py
from flask import jsonify, request
from werkzeug.security import generate_password_hash
#from app import app
from extensions import db
from models import Product, User, Category, Order, OrderItem
from sqlalchemy.exc import IntegrityError, SQLAlchemyError
from psycopg2.errors import UniqueViolation
from validation import validate_product_data

def init_routes(app):
    @app.route('/')
    def home():
        return jsonify({"status": "ok"}), 200


    # ==========================================
    # PRODUCTS
    # ==========================================

    @app.route('/products', methods=['GET'])
    def get_products():
        try:
            products = Product.query.all()
            return jsonify([product.to_dict() for product in products]), 200
        except SQLAlchemyError as e:
            db.session.rollback()
            return jsonify({"error": "Database error", "detail": str(e)}), 500
        except Exception as e:
            db.session.rollback()
            return jsonify({"error": "Internal server error", "detail": str(e)}), 500


    @app.route('/products/<int:product_id>', methods=['GET'])
    def get_product(product_id):
        try:
            product = db.session.get(Product, product_id)
            if not product:
                return jsonify({"error": "Product not found"}), 404
            return jsonify(product.to_dict()), 200
        except SQLAlchemyError as e:
            db.session.rollback()
            return jsonify({"error": "Database error", "detail": str(e)}), 500
        except Exception as e:
            db.session.rollback()
            return jsonify({"error": "Internal server error", "detail": str(e)}), 500


    @app.route('/products', methods=['POST'])
    def create_product():
        try:
            data = request.get_json() or {}

            # Validasi dari validation.py (sesuaikan jika return-nya berbeda)
            errors = validate_product_data(data)
            if errors:
                return jsonify({"error": errors}), 400

            product = Product(
                name=data['name'],
                price=data['price'],
                stock=data.get('stock', 0),
                category_id=data['category_id']
            )
            db.session.add(product)
            db.session.commit()
            return jsonify(product.to_dict()), 201
        except IntegrityError as e:
            db.session.rollback()
            if isinstance(e.orig, UniqueViolation):
                return jsonify({"error": "Duplicate product entry", "detail": str(e.orig)}), 409
            return jsonify({"error": "Integrity error (check category_id or required fields)", "detail": str(e.orig)}), 409
        except SQLAlchemyError as e:
            db.session.rollback()
            return jsonify({"error": "Database error", "detail": str(e)}), 500
        except Exception as e:
            db.session.rollback()
            return jsonify({"error": "Internal server error", "detail": str(e)}), 500


    @app.route('/products/<int:product_id>', methods=['PUT'])
    def update_product(product_id):
        try:
            product = db.session.get(Product, product_id)
            if not product:
                return jsonify({"error": "Product not found"}), 404

            data = request.get_json() or {}
            product.name = data.get('name', product.name)
            product.price = data.get('price', product.price)
            product.stock = data.get('stock', product.stock)
            product.category_id = data.get('category_id', product.category_id)

            db.session.commit()
            return jsonify(product.to_dict()), 200
        except IntegrityError as e:
            db.session.rollback()
            return jsonify({"error": "Conflict / Integrity error", "detail": str(e.orig)}), 409
        except SQLAlchemyError as e:
            db.session.rollback()
            return jsonify({"error": "Database error", "detail": str(e)}), 500
        except Exception as e:
            db.session.rollback()
            return jsonify({"error": "Internal server error", "detail": str(e)}), 500


    @app.route('/products/<int:product_id>', methods=['DELETE'])
    def delete_product(product_id):
        try:
            product = db.session.get(Product, product_id)
            if not product:
                return jsonify({"error": "Product not found"}), 404

            db.session.delete(product)
            db.session.commit()
            return jsonify({"message": "Product deleted"}), 200
        except IntegrityError as e:
            db.session.rollback()
            return jsonify({"error": "Cannot delete product linked to orders", "detail": str(e.orig)}), 409
        except SQLAlchemyError as e:
            db.session.rollback()
            return jsonify({"error": "Database error", "detail": str(e)}), 500
        except Exception as e:
            db.session.rollback()
            return jsonify({"error": "Internal server error", "detail": str(e)}), 500


    # ==========================================
    # USERS
    # ==========================================

    @app.route('/users', methods=['GET'])
    def get_users():
        try:
            users = User.query.all()
            return jsonify([user.to_dict() for user in users]), 200
        except SQLAlchemyError as e:
            db.session.rollback()
            return jsonify({"error": "Database error", "detail": str(e)}), 500
        except Exception as e:
            db.session.rollback()
            return jsonify({"error": "Internal server error", "detail": str(e)}), 500


    @app.route('/users/<int:user_id>', methods=['GET'])
    def get_user(user_id):
        try:
            user = db.session.get(User, user_id)
            if not user:
                return jsonify({"error": "User not found"}), 404
            return jsonify(user.to_dict()), 200
        except SQLAlchemyError as e:
            db.session.rollback()
            return jsonify({"error": "Database error", "detail": str(e)}), 500
        except Exception as e:
            db.session.rollback()
            return jsonify({"error": "Internal server error", "detail": str(e)}), 500


    @app.route('/users', methods=['POST'])
    def create_user():
        try:
            data = request.get_json() or {}
            if not data.get('username') or not data.get('email') or not data.get('password'):
                return jsonify({"error": "username, email, and password are required"}), 400

            user = User(
                username=data['username'],
                email=data['email'],
                password_hash=generate_password_hash(data['password'])
            )
            db.session.add(user)
            db.session.commit()
            return jsonify(user.to_dict()), 201
        except IntegrityError as e:
            db.session.rollback()
            if isinstance(e.orig, UniqueViolation):
                return jsonify({"error": "Username or email already exists", "detail": str(e.orig)}), 409
            return jsonify({"error": "Conflict / Integrity error", "detail": str(e.orig)}), 409
        except SQLAlchemyError as e:
            db.session.rollback()
            return jsonify({"error": "Database error", "detail": str(e)}), 500
        except Exception as e:
            db.session.rollback()
            return jsonify({"error": "Internal server error", "detail": str(e)}), 500


    @app.route('/users/<int:user_id>', methods=['PUT'])
    def update_user(user_id):
        try:
            user = db.session.get(User, user_id)
            if not user:
                return jsonify({"error": "User not found"}), 404

            data = request.get_json() or {}
            user.username = data.get('username', user.username)
            user.email = data.get('email', user.email)
            if data.get('password'):
                user.password_hash = generate_password_hash(data['password'])

            db.session.commit()
            return jsonify(user.to_dict()), 200
        except IntegrityError as e:
            db.session.rollback()
            if isinstance(e.orig, UniqueViolation):
                return jsonify({"error": "Username or email already exists", "detail": str(e.orig)}), 409
            return jsonify({"error": "Conflict / Integrity error", "detail": str(e.orig)}), 409
        except SQLAlchemyError as e:
            db.session.rollback()
            return jsonify({"error": "Database error", "detail": str(e)}), 500
        except Exception as e:
            db.session.rollback()
            return jsonify({"error": "Internal server error", "detail": str(e)}), 500


    @app.route('/users/<int:user_id>', methods=['DELETE'])
    def delete_user(user_id):
        try:
            user = db.session.get(User, user_id)
            if not user:
                return jsonify({"error": "User not found"}), 404

            db.session.delete(user)
            db.session.commit()
            return jsonify({"message": "User deleted"}), 200
        except IntegrityError as e:
            db.session.rollback()
            return jsonify({"error": "Cannot delete user linked to orders", "detail": str(e.orig)}), 409
        except SQLAlchemyError as e:
            db.session.rollback()
            return jsonify({"error": "Database error", "detail": str(e)}), 500
        except Exception as e:
            db.session.rollback()
            return jsonify({"error": "Internal server error", "detail": str(e)}), 500


    # ==========================================
    # CATEGORIES
    # ==========================================

    @app.route('/categories', methods=['GET'])
    def get_categories():
        try:
            categories = Category.query.all()
            return jsonify([category.to_dict() for category in categories]), 200
        except SQLAlchemyError as e:
            db.session.rollback()
            return jsonify({"error": "Database error", "detail": str(e)}), 500
        except Exception as e:
            db.session.rollback()
            return jsonify({"error": "Internal server error", "detail": str(e)}), 500


    @app.route('/categories/<int:category_id>', methods=['GET'])
    def get_category(category_id):
        try:
            category = db.session.get(Category, category_id)
            if not category:
                return jsonify({"error": "Category not found"}), 404
            return jsonify(category.to_dict()), 200
        except SQLAlchemyError as e:
            db.session.rollback()
            return jsonify({"error": "Database error", "detail": str(e)}), 500
        except Exception as e:
            db.session.rollback()
            return jsonify({"error": "Internal server error", "detail": str(e)}), 500


    @app.route('/categories', methods=['POST'])
    def create_category():
        try:
            data = request.get_json() or {}
            if not data.get('name'):
                return jsonify({"error": "Category name is required"}), 400

            category = Category(
                name=data['name'],
                description=data.get('description')
            )
            db.session.add(category)
            db.session.commit()
            return jsonify(category.to_dict()), 201
        except IntegrityError as e:
            db.session.rollback()
            if isinstance(e.orig, UniqueViolation):
                return jsonify({"error": "Category name already exists", "detail": str(e.orig)}), 409
            return jsonify({"error": "Conflict / Integrity error", "detail": str(e.orig)}), 409
        except SQLAlchemyError as e:
            db.session.rollback()
            return jsonify({"error": "Database error", "detail": str(e)}), 500
        except Exception as e:
            db.session.rollback()
            return jsonify({"error": "Internal server error", "detail": str(e)}), 500


    @app.route('/categories/<int:category_id>', methods=['PUT'])
    def update_category(category_id):
        try:
            category = db.session.get(Category, category_id)
            if not category:
                return jsonify({"error": "Category not found"}), 404

            data = request.get_json() or {}
            category.name = data.get('name', category.name)
            category.description = data.get('description', category.description)

            db.session.commit()
            return jsonify(category.to_dict()), 200
        except IntegrityError as e:
            db.session.rollback()
            if isinstance(e.orig, UniqueViolation):
                return jsonify({"error": "Category name already exists", "detail": str(e.orig)}), 409
            return jsonify({"error": "Conflict / Integrity error", "detail": str(e.orig)}), 409
        except SQLAlchemyError as e:
            db.session.rollback()
            return jsonify({"error": "Database error", "detail": str(e)}), 500
        except Exception as e:
            db.session.rollback()
            return jsonify({"error": "Internal server error", "detail": str(e)}), 500


    @app.route('/categories/<int:category_id>', methods=['DELETE'])
    def delete_category(category_id):
        try:
            category = db.session.get(Category, category_id)
            if not category:
                return jsonify({"error": "Category not found"}), 404

            db.session.delete(category)
            db.session.commit()
            return jsonify({"message": "Category deleted"}), 200
        except IntegrityError as e:
            db.session.rollback()
            return jsonify({"error": "Cannot delete category that still has products", "detail": str(e.orig)}), 409
        except SQLAlchemyError as e:
            db.session.rollback()
            return jsonify({"error": "Database error", "detail": str(e)}), 500
        except Exception as e:
            db.session.rollback()
            return jsonify({"error": "Internal server error", "detail": str(e)}), 500


    # ==========================================
    # ORDERS
    # ==========================================

    @app.route('/orders', methods=['GET'])
    def get_orders():
        try:
            orders = Order.query.all()
            return jsonify([order.to_dict() for order in orders]), 200
        except SQLAlchemyError as e:
            db.session.rollback()
            return jsonify({"error": "Database error", "detail": str(e)}), 500
        except Exception as e:
            db.session.rollback()
            return jsonify({"error": "Internal server error", "detail": str(e)}), 500


    @app.route('/orders/<int:order_id>', methods=['GET'])
    def get_order(order_id):
        try:
            order = db.session.get(Order, order_id)
            if not order:
                return jsonify({"error": "Order not found"}), 404
            return jsonify(order.to_dict()), 200
        except SQLAlchemyError as e:
            db.session.rollback()
            return jsonify({"error": "Database error", "detail": str(e)}), 500
        except Exception as e:
            db.session.rollback()
            return jsonify({"error": "Internal server error", "detail": str(e)}), 500


    @app.route('/orders', methods=['POST'])
    def create_order():
        try:
            data = request.get_json() or {}
            if not data.get('user_id'):
                return jsonify({"error": "user_id is required"}), 400

            order = Order(
                user_id=data['user_id'],
                status=data.get('status', 'pending'),
                total_amount=data.get('total_amount', 0)
            )
            db.session.add(order)
            db.session.commit()
            return jsonify(order.to_dict()), 201
        except IntegrityError as e:
            db.session.rollback()
            return jsonify({"error": "Conflict / Integrity error (check user_id)", "detail": str(e.orig)}), 409
        except SQLAlchemyError as e:
            db.session.rollback()
            return jsonify({"error": "Database error", "detail": str(e)}), 500
        except Exception as e:
            db.session.rollback()
            return jsonify({"error": "Internal server error", "detail": str(e)}), 500


    @app.route('/orders/<int:order_id>', methods=['PUT'])
    def update_order(order_id):
        try:
            order = db.session.get(Order, order_id)
            if not order:
                return jsonify({"error": "Order not found"}), 404

            data = request.get_json() or {}
            order.status = data.get('status', order.status)
            order.total_amount = data.get('total_amount', order.total_amount)

            db.session.commit()
            return jsonify(order.to_dict()), 200
        except IntegrityError as e:
            db.session.rollback()
            return jsonify({"error": "Conflict / Integrity error", "detail": str(e.orig)}), 409
        except SQLAlchemyError as e:
            db.session.rollback()
            return jsonify({"error": "Database error", "detail": str(e)}), 500
        except Exception as e:
            db.session.rollback()
            return jsonify({"error": "Internal server error", "detail": str(e)}), 500


    @app.route('/orders/<int:order_id>', methods=['DELETE'])
    def delete_order(order_id):
        try:
            order = db.session.get(Order, order_id)
            if not order:
                return jsonify({"error": "Order not found"}), 404

            db.session.delete(order)
            db.session.commit()
            return jsonify({"message": "Order deleted"}), 200
        except IntegrityError as e:
            db.session.rollback()
            return jsonify({"error": "Conflict / Integrity error", "detail": str(e.orig)}), 409
        except SQLAlchemyError as e:
            db.session.rollback()
            return jsonify({"error": "Database error", "detail": str(e)}), 500
        except Exception as e:
            db.session.rollback()
            return jsonify({"error": "Internal server error", "detail": str(e)}), 500


    # ==========================================
    # ORDER ITEMS
    # ==========================================

    @app.route('/order-items', methods=['GET'])
    def get_order_items():
        try:
            items = OrderItem.query.all()
            return jsonify([item.to_dict() for item in items]), 200
        except SQLAlchemyError as e:
            db.session.rollback()
            return jsonify({"error": "Database error", "detail": str(e)}), 500
        except Exception as e:
            db.session.rollback()
            return jsonify({"error": "Internal server error", "detail": str(e)}), 500


    @app.route('/order-items/<int:item_id>', methods=['GET'])
    def get_order_item(item_id):
        try:
            item = db.session.get(OrderItem, item_id)
            if not item:
                return jsonify({"error": "OrderItem not found"}), 404
            return jsonify(item.to_dict()), 200
        except SQLAlchemyError as e:
            db.session.rollback()
            return jsonify({"error": "Database error", "detail": str(e)}), 500
        except Exception as e:
            db.session.rollback()
            return jsonify({"error": "Internal server error", "detail": str(e)}), 500


    @app.route('/order-items', methods=['POST'])
    def create_order_item():
        try:
            data = request.get_json() or {}
            item = OrderItem(
                order_id=data['order_id'],
                product_id=data['product_id'],
                quantity=data['quantity'],
                price_at_purchase=data['price_at_purchase']
            )
            db.session.add(item)
            db.session.commit()
            return jsonify(item.to_dict()), 201
        except IntegrityError as e:
            db.session.rollback()
            return jsonify({"error": "Conflict / Integrity error (check order_id or product_id)", "detail": str(e.orig)}), 409
        except SQLAlchemyError as e:
            db.session.rollback()
            return jsonify({"error": "Database error", "detail": str(e)}), 500
        except Exception as e:
            db.session.rollback()
            return jsonify({"error": "Internal server error", "detail": str(e)}), 500


    @app.route('/order-items/<int:item_id>', methods=['PUT'])
    def update_order_item(item_id):
        try:
            item = db.session.get(OrderItem, item_id)
            if not item:
                return jsonify({"error": "OrderItem not found"}), 404

            data = request.get_json() or {}
            item.quantity = data.get('quantity', item.quantity)
            item.price_at_purchase = data.get('price_at_purchase', item.price_at_purchase)

            db.session.commit()
            return jsonify(item.to_dict()), 200
        except IntegrityError as e:
            db.session.rollback()
            return jsonify({"error": "Conflict / Integrity error", "detail": str(e.orig)}), 409
        except SQLAlchemyError as e:
            db.session.rollback()
            return jsonify({"error": "Database error", "detail": str(e)}), 500
        except Exception as e:
            db.session.rollback()
            return jsonify({"error": "Internal server error", "detail": str(e)}), 500


    @app.route('/order-items/<int:item_id>', methods=['DELETE'])
    def delete_order_item(item_id):
        try:
            item = db.session.get(OrderItem, item_id)
            if not item:
                return jsonify({"error": "OrderItem not found"}), 404

            db.session.delete(item)
            db.session.commit()
            return jsonify({"message": "OrderItem deleted"}), 200
        except IntegrityError as e:
            db.session.rollback()
            return jsonify({"error": "Conflict / Integrity error", "detail": str(e.orig)}), 409
        except SQLAlchemyError as e:
            db.session.rollback()
            return jsonify({"error": "Database error", "detail": str(e)}), 500
        except Exception as e:
            db.session.rollback()
            return jsonify({"error": "Internal server error", "detail": str(e)}), 500