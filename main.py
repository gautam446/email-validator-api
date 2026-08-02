from fastapi import FastAPI
from pydantic import BaseModel, EmailStr

app = FastAPI()

FREE_PROVIDERS = [
    "gmail.com",
    "yahoo.com",
    "outlook.com",
    "hotmail.com",
    "icloud.com"
]


class EmailData(BaseModel):
    email: EmailStr


@app.post("/validate")
def validate_email(data: EmailData):

    username = data.email.split("@")[0]
    domain = data.email.split("@")[1]

    return {
        "email": data.email,
        "username": username,
        "domain": domain,
        "free_provider": domain in FREE_PROVIDERS,
        "valid": True
    }