from sqlalchemy import  func, or_, Integer
from sqlalchemy.orm import Session
from models.product import Product
DEFAULT_SIMILARITY_THRESHOLD = 0.3

def full_text_search(
    db: Session, 
    query: str, 
    similarity_threshold: float = DEFAULT_SIMILARITY_THRESHOLD
):
 
    
    search_query = func.to_tsquery('simple', query)
    
    rank = func.ts_rank_cd(
        Product.search_vector,
        search_query,
        Integer.bitor(2, 4) 
    )
    
    similarity = func.word_similarity(query, Product.name)
    
    results = db.query(Product).add_columns(
        rank.label('rank'),
        similarity.label('similarity')
    ).filter(
        or_(
            Product.search_vector.op('@@')(search_query),
            func.word_similarity(query, Product.name) >= similarity_threshold
        )
    ).order_by(
        rank.desc(),
        similarity.desc()
    ).all()
    
    return [result.Product for result in results]