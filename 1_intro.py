from fastapi import FastAPI

# creating server
app = FastAPI()

@app.get("/")
def home():
    return "Welcome to FastApi intro page"

@app.get("/contact")
def contact():
    return "You can connect us any time"