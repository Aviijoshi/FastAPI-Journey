from fastapi import FastAPI
from mockdata import products
from dtos import ProductDTO
app = FastAPI()

# Getting data from server = get

#storing data to database=post

#update data = put

#delete data = delete 

#Today we will study different types of http methos
#how to validate data -DTOS
#how to  call different http methos -Any tool or wott




#TYPES OF HTTP METHODS

@app.post("/create_product")
#Dto=product ka format validate
def create_product(product_data:ProductDTO):
    product_data = product_data.model_dump()
    products.append(product_data)
    return {
        "status":"Product created successfully","data":products
    }


# UPDATING

@app.put("/update_product/{product_id}")
def update_product(product_data:ProductDTO,product_id:int):
#enumerate() product ke saath uska index bhi deta hai.
    for index,oneProduct in enumerate(products):
        if oneProduct.get("id")==product_id:
            products[index] = product_data
            return{
        "status":"Updated Product success","product":product_data
    }
        return{
            "rpdocut not found with this id"
        }


# DELETING

@app.delete("/delete_product/{product_id}")
def deleted_product(product_id:int):
    # finding index 
    for index,oneProduct in enumerate(products):
        if oneProduct.get("id") == product_id:
            deleted_product = products.pop(index)
    return {
        "status":"product deleted sucessfully","product":deleted_product
    }
    return {
        "error":"product not deleted sucessfully"
    }