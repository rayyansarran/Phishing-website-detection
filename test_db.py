import sqlite3
from flask import Flask
from flask_sqlalchemy import SQLAlchemy

print("Testing raw sqlite3...")
try:
    conn = sqlite3.connect(":memory:")
    c = conn.cursor()
    c.execute("CREATE TABLE test (id INTEGER PRIMARY KEY)")
    print("Raw sqlite3 success.")
except Exception as e:
    print(f"Raw sqlite3 failed: {e}")

print("\nTesting Flask-SQLAlchemy...")
app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
db = SQLAlchemy(app)

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)

try:
    with app.app_context():
        db.create_all()
        print("Flask-SQLAlchemy success.")
except Exception as e:
    print(f"Flask-SQLAlchemy failed: {e}")
    import traceback
    traceback.print_exc()
