from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# CORS FIX
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

users_db = {
    "areeba": {"pin": 1234, "balance": 2000},
    "anusha": {"pin": 1111, "balance": 1500},
    "fatima": {"pin": 2222, "balance": 3000}
}

@app.get("/authenticate")
def authenticate(name: str, pin: int):
    name = name.lower()

    if name not in users_db:
        raise HTTPException(status_code=404, detail="User not found")

    if users_db[name]["pin"] != pin:
        raise HTTPException(status_code=401, detail="Incorrect PIN")

    return {
        "message": "Login successful!",
        "balance": users_db[name]["balance"]
    }

@app.get("/bank-transfer")
def bank_transfer(sender: str, pin: int, receiver: str, amount: int):
    sender = sender.lower()
    receiver = receiver.lower()

    if sender not in users_db:
        raise HTTPException(status_code=404, detail="Sender not found")

    if receiver not in users_db:
        raise HTTPException(status_code=404, detail="Receiver not found")

    if users_db[sender]["pin"] != pin:
        raise HTTPException(status_code=401, detail="Incorrect PIN")

    if users_db[sender]["balance"] < amount:
        raise HTTPException(status_code=400, detail="Not enough balance")

    users_db[sender]["balance"] -= amount
    users_db[receiver]["balance"] += amount

    return {
        "message": "Transfer successful",
        "sender_new_balance": users_db[sender]["balance"],
        "receiver_new_balance": users_db[receiver]["balance"]
    }
