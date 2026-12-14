from pydantic import BaseModel, Field

class ProductCreate(BaseModel):
    name: str = Field(min_length= 2, max_length=100)
    description:str
    price:float = Field(gt=0)
    quantity:int = Field(ge=0)

class ProductUpdate(BaseModel):
    name : str | None = Field(default=None, min_length=2,
                              max_length=100)
    description: str | None = None
    price: float | None = Field(default= None, gt=0)
    quantity:int | None = Field(default= None, ge=0)
