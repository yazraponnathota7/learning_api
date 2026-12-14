from fastapi import FastAPI
from pydantic import BaseModel, Field
from routers.products import router as products_router

app = FastAPI(
    title="Product management API",
    description="API for managinng products",
    version="1.0.0"
)

app.include_router(products_router)



@app.get("/")
def home():
    return {"message" : "Product Management API is running.."}