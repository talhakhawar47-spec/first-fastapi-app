#This brings the FastAPI into your code
from fastapi import FastAPI
#This turn on the FastAPI app
app = FastAPI()
#first endpoint
@app.get("/")
def home():
    return {"message": "Hello you!"}
#second endpoint
@app.get("/send")
def send_message(name: str):
    return {"message": f"Hello {name}!"}
#third endpoint
@app.post("/message")
def create_message(text: str):
    return {"received": text}   
#fourth ENDPOINT 
@app.get("/test")
def test():
    return {"status": "working!"}