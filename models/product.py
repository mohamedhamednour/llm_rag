from sqlalchemy import Column, String, Float, Index, event
from sqlalchemy.dialects.postgresql import UUID as PG_UUID, TSVECTOR, ARRAY
from sqlalchemy.ext.declarative import declarative_base
import uuid
from llm.ollma.embeddings import embeddings
from pgvector.sqlalchemy import Vector

# قاعدة البيانات
Base = declarative_base()


# --- تعريف جدول المنتجات ---
class Product(Base):
    __tablename__ = "products"

    id = Column(PG_UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, unique=True, index=True)
    name = Column(String, nullable=False)
    description = Column(String, nullable=True)
    price = Column(Float, nullable=False)
    search_vector = Column(TSVECTOR, nullable=True)
    embedding = Column(Vector(1536), nullable=True)  # عدد الأبعاد للـ embedding

    # Index للبحث النصي
    __table_args__ = (
        Index("ix_product_search_vector", "search_vector", postgresql_using="gin"),
        Index("ix_product_embedding", "embedding", postgresql_using="ivfflat"),  # pgvector index

    )

# --- قبل إدخال أو تحديث المنتج ---
@event.listens_for(Product, "before_insert")
@event.listens_for(Product, "before_update")
def update_search_vector(mapper, connection, target):
    search_text = f"{target.name or ''} {target.description or ''}".strip()
    if search_text:
        try:
            emb_vector = embeddings.embed_query(search_text)
            target.embedding = emb_vector
        except Exception as e:
            print(f"Error generating embedding: {e}")
  
        
