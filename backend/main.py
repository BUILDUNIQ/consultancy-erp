from fastapi import FastAPI

app = FastAPI(title="Consultancy ERP Backend")

@app.get("/")
def root():
    return {"message": "Consultancy ERP Backend Running"}
    