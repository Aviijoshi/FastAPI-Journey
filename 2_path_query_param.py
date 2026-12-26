from fastapi import FastAPI,Request
# fetching data
from mockdata import products
app = FastAPI()

@app.get("/products")
def get_products():
    return products

# But what if we wanna see specific products only? Thats where path parameter comes in 

#And for searching we use query parameter by using   ?id =1

#Path params
@app.get("/product/{product_id}/{date}")
def get_one_product(product_id:int):
    #if product avaibale with the id return all products else error

    product = None
    for oneProduct in products:
        if oneProduct.get("id")==product_id:
            return oneProduct

        
    return {
        "error":"Product not found for this id"
    }


# Query parameters

# @app.get("/greet")
# def greet_user(name:str,age:int):
#     return{
#         "greet":f"Helllo {name} how are you your age is {age}"
#     }

@app.get("/greet")
def greet_user(request:Request):

    # Ab jo naam url me manually dalenge wo console me show hoga
    query_params = dict(request.query_params)
    print(query_params)

    # Now wahi param jo console me hai wo frontend pe show honge
    return{
        "greet":f"Helllo {query_params.get("name")}  how are you your age is "
    }