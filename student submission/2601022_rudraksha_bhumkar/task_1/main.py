from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return{
        "message":"Welcome to this server"
    }

@app.get("/health") 

def health():
    return{
        "message":"Server is fine"
    }


