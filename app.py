from flask import Flask, jsonify
#from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from extensions import db  # Import the db instance from extensions.py



app = Flask(__name__)

# TODO 1: Set SQLALCHEMY_DATABASE_URI to connect to your local PostgreSQL 'store_db'
# Format: postgresql://username:password@host/database_name
app.config['SQLALCHEMY_DATABASE_URI'] = 'postgresql+psycopg2://postgres:axelia212@localhost:5432/Revo_shop'

# TODO 2: Set SQLALCHEMY_TRACK_MODIFICATIONS to False
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
 

db.init_app(app)
# init migrate
migrate = Migrate(app, db)
import models  # Import models after initializing db and migrate
from routes import init_routes
init_routes(app) 
if __name__ == '__main__':
    app.run(debug=True)

#from models import User, Category, Product, Order, OrderItem 
