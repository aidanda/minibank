from fastapi import FastAPI
from app.repository import (
    get_all_accounts,
    create_account,
    get_account,
    update_account,
    delete_account
)
from app.models import Account

app = FastAPI()

@app.get("/", tags=["Health"])
def health():
    return {"message": "API running"}

@app.get("/accounts", tags=["Accounts"])
def get_accounts():
    return get_all_accounts()

@app.post("/accounts", tags=["Accounts"])
def add_account(account: Account):
    return create_account(account)

@app.get("/accounts/{account_id}", tags=["Accounts"])
def get_one(account_id: int):
    return get_account(account_id)

@app.put("/accounts/{account_id}", tags=["Accounts"])
def edit_account(account_id: int, account: Account):
    return update_account(account_id, account)

@app.delete("/accounts/{account_id}", tags=["Accounts"])
def remove_account(account_id: int):
    return delete_account(account_id)