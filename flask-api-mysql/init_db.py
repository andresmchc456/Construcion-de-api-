from app import app
from database import db
from models.user_model import User

# Crear todas las tablas en la BD
with app.app_context():
    db.create_all()
    print("✅ Tablas creadas exitosamente en la BD")
