from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def home():
    return {
        "message": "Welcome to Enterprise Data Analyst AI!"
    }

@app.get("/health") 
def health():
    return {
        "status": "healthy"
    }

@app.get("/about")
def about():
    return {
        "project": "Enterprise Data Analyst AI",
        "version": "1.0.0",
        "author": "Sujan Mishra"
    }