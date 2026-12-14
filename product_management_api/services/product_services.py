def create_product_service(product_data,products,next_product_id):

    products[next_product_id] = {
        "id": next_product_id,
        **product_data
    }

    return products[next_product_id]


def get_all_products_service(products):
    return list(products.values())


def get_product_by_id_service(product_id, products):
    return products.get(product_id)


def update_products_sevice(product_id, product_data, products):
    products[product_id] = {

        "id" : product_id,
        **product_data
    }

    return products[product_id]


def patch_product_service(product_id, update_data, products):
    products[product_id].update(update_data)

    return products[product_id]

def delete_product_service(product_id, products):
   deleted_product =  products.pop(product_id)

   return deleted_product


