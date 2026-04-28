from fastapi import FastAPI

app = FastAPI(title="API v0.1.0")


@app.get("/")
async def root():
    return {"message": "Hello World", "version": "0.1.0"}


@app.get("/version")
async def version():
    return {"version": "0.1.0"}
