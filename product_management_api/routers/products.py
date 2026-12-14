from fastapi import APIRouter, HTTPException
from schemas.product import ProductCreate, ProductUpdate
from services.product_services import (create_product_service, 
                                       get_all_products_service,
                                       get_product_by_id_service,
                                       update_products_sevice,
                                       patch_product_service,
                                       delete_product_service)



router = APIRouter(
prefix = "/products",
tags = ["products"]
)

products = {}
next_product_id = 1
 
@router.post("/")
def create_product(product: ProductCreate):
    global next_product_id

    create_product = create_product_service(

        product_data= product.model_dump(),
        products = products,
        next_product_id = next_product_id
    )

    # product_id = next_product_id

    # products[product_id] = {
    #     "id" :product_id,
    #     **product.model_dump() #convert pydantic model into dictionary
    # }

    next_product_id += 1

    return create_product


@router.get("/")
def get_all_products():
    return get_all_products_service(products)

@router.get("/{product_id}")
def get_product(product_id:int):

    product  = get_product_by_id_service(product_id,
                                         products)

    if product is None:
        raise HTTPException(
            status_code = 404,
            detail="Product not found"
        )

    return product


@router.put("/{product_id}")
def update_product(product_id:int, product:ProductCreate):

    if product_id not in products:
        raise HTTPException(
            status_code = 404,
            detail = "Not found"
        )

    updated_product = update_products_sevice(
        product_id = product_id,
        product_data= product.model_dump(),
        products=products

    )

    return updated_product


@router.patch("/{product_id}")
def patch_product(product_id:int, product:ProductUpdate):
    if product_id not in products:
        raise HTTPException(
            status_code=404,
            detail="product not found"
        )

    update_data = product.model_dump(exclude_unset=True)

    update_product = patch_product_service(
        product_id = product_id,
        update_data = update_data,
        products = products
    )


    return products[product_id]

@router.delete("/{product_id}")
def delete_product(product_id:int):
    if product_id not in products:
        raise HTTPException(
            status_code = 404,
            detail = "not found.."
        )

    delete_product = delete_product_service(
        product_id = product_id,
        products = products
    )

    return{
        "message" : "product deleted.",
        "product" : delete_product
    }