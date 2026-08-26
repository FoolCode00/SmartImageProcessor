from fastapi import FastAPI

app = FastAPI(title="Smart Image Processor API")

@app.get("/")
def read_root():
    return {"message": "¡API de Smart Image Processor funcionando correctamente!"}