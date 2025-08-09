import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    DB_USER = os.getenv('DB_USER')
    DB_PASSWORD = os.getenv('DB_PASSWORD')
    DB_HOST = os.getenv('DB_HOST', 'localhost')
    DB_PORT = os.getenv('DB_PORT', '5432')
    DB_NAME = os.getenv('DB_NAME')

    print(f"Connecting to DB with user={DB_USER}, host={DB_HOST}, port={DB_PORT}, dbname={DB_NAME}")

    # Convierte DB_PORT a int en la URI y también en configuración si fuera necesario
    port_int = int(DB_PORT) if DB_PORT and DB_PORT.isdigit() else 5432

    SQLALCHEMY_DATABASE_URI = (
        f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{port_int}/{DB_NAME}"
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False
