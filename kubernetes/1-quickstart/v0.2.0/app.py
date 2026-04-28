from fastapi import FastAPI

app = FastAPI(title="API v0.2.0")


@app.get("/")
async def root():
    return {"message": "Hello World", "version": "0.2.0"}


@app.get("/version")
async def version():
    return {"version": "0.2.0"}


@app.get("/health")
async def health():
    return {"status": "healthy", "version": "0.2.0"}
