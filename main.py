from __future__ import annotations
from fastapi import FastAPI
import uvicorn
from app.routes import user
#from app.routes import transaction
from app.database import create_db_and_tables
app = FastAPI()

app.include_router(user.router)
#app.include_router(transaction.router)

@app.on_event("startup")
def on_startup():
    create_db_and_tables()


@app.get("/")
def read_root():
    return {"message": "Welcome to the Banking API"}


def main():
    uvicorn.run(app, host="0.0.0.0", port=8000)

if __name__ == "__main__":
    main()

else:
    uvicorn.run(app, host="0.0.0.0", port=8000)

