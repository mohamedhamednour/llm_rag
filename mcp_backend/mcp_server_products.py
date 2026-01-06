from fastmcp import FastMCP
from sqlalchemy.orm import Session
from core.database import SessionLocal
from models.product import Product
from typing import List, Dict, Any
from sqlalchemy import func, select

# Create MCP server

mcp = FastMCP(
    name="product_database",
    instructions="Access to the company's product catalog database"
)



def get_db():
    """Database session generator"""
    db: Session = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@mcp.tool()
def get_products() -> Dict[str, Any]:
    """
    Retrieve all products from the company's product database.
    
    This tool provides access to the complete product catalog including:
    - Product ID: Unique identifier for each product
    - Product Name: The name/title of the product
    - Description: Detailed information about the product
    - Price: Current price in your currency
    
    Use this tool when users ask about:
    - Available products
    - Product catalog
    - Product information
    - Pricing details
    - "What products do you have?"
    - "Show me all items"
    
    Returns:
        dict: A dictionary containing a 'products' list with product details
    """
    db = SessionLocal()
    try:
        products = db.query(Product).all()
        
        result = {
            'products': [
                {
                    'name': product.name,
                    'description': product.description,
                    'price': float(product.price) if product.price else 0.0,     
                } for product in products
            ],
            'count': len(products)
        }
        
        return result
        
    except Exception as e:
        return {
            'error': str(e),
            'products': []
        }
    finally:
        db.close()



@mcp.tool()
def search_products_semantic_tool(query: str) -> dict:
    """
    بحث دلالي ذكي في المنتجات باستخدام AI embeddings.
    
    Args:
        query: أي وصف للمنتج المطلوب
    
    Returns:
        dict: قائمة بأقرب المنتجات للوصف
    """
    from llm.ollma.embeddings import embeddings
    query_embedding = embeddings.embed_query(query)

    db = SessionLocal()
    try:

        products = (
        db.query(
            Product,
            Product.embedding.cosine_distance(query_embedding).label("similarity_score")
        )
        .order_by("similarity_score")
        .limit(5)
        .all()
        )
        # 3. تحويل النتائج لقائمة dict
        products_list = [
            {
                "id": product.id,
                "name": product.name,
                "description": product.description,
                "price": float(product.price) if product.price else 0.0,
                "similarity_score": similarity_score
            }
            for product, similarity_score in products
        ]

        return {
            "query": query,
            "results": products_list,
            "count": len(products_list)
        }

    except Exception as e:
        return {"error": str(e), "results": []}
    finally:
        db.close()
  
if __name__ == "__main__":
    # This runs the server, defaulting to STDIO transport
    mcp.run()