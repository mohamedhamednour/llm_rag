from sqlalchemy import create_engine, inspect, text
from core.database import DATABASE_URL
import os

def check_db():
    print(f"Connecting to {DATABASE_URL}")
    engine = create_engine(DATABASE_URL)
    inspector = inspect(engine)
    tables = inspector.get_table_names()
    print(f"Tables found: {tables}")
    
    if 'alembic_version' in tables:
        with engine.connect() as conn:
            result = conn.execute(text("SELECT version_num FROM alembic_version"))
            print(f"Alembic version: {result.fetchall()}")

if __name__ == "__main__":
    check_db()
