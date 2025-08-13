from fastapi import FastAPI

app = FastAPI()

@app.get("/health")
def health_check():
    return {"status": "ok"}

@app.get("/explain")
def explain_stub():
    return {"explanation": "В разработке"}
