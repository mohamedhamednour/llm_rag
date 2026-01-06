from sqlalchemy import create_engine, text
from core.database import DATABASE_URL

def reset_db():
    print(f"Resetting database at {DATABASE_URL}")
    engine = create_engine(DATABASE_URL)
    with engine.connect() as conn:
        conn.execute(text("DROP TABLE IF EXISTS alembic_version CASCADE"))
        conn.execute(text("DROP TABLE IF EXISTS products CASCADE"))
        conn.execute(text("DROP TABLE IF EXISTS chats CASCADE"))
        conn.commit()
    print("Database reset complete.")

if __name__ == "__main__":
    reset_db()
