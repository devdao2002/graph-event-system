from fastapi import FastAPI
from app.api.routes import task,query

app = FastAPI(title="Graph Event System")

app.include_router(task.router)
app.include_router(query.router)

@app.get("/health")
def health():
    return {"status": "ok"}