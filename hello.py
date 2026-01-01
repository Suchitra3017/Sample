from fastapi import FastAPI

app=FastAPI()

@app.get("/")
def hello():
    return {"This is a simple fastapi program"}