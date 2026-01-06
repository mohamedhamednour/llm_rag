from fastapi import FastAPI
import uvicorn
from api.items import router as items_router 
from api.product import router as product_router
from api.chat import router as chat_app
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(items_router, prefix="/api")  
app.include_router(product_router, prefix="/api")
app.include_router(chat_app, prefix="/api")

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
