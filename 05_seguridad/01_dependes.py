from fastapi import FastAPI, Depends, HTTPException
from typing import Annotated

app = FastAPI()

## Ejemplo de dependencia N1
class EmailService:
    def send_email(self, recipient: str, message: str):
        print(f"Sending email to {recipient} : {message}")
        return {"status": "sent", "recipient": recipient, "message": message}

def get_email_service():
    return EmailService()

EmailServiceDep = Annotated[EmailService, Depends(get_email_service)]

@app.post("/send-email")
def send_email_endpoint(recipient: str, message: str, email_service: EmailServiceDep):
    return email_service.send_email(recipient, message)


## Ejemplo de dependencia N2
class AuthService:
    def authenticate(self, token: str):
        if token == "mi_token":
            return True
        else:
            raise HTTPException(status_code=401, detail="Unauthorized")

def get_auth_service():
    return AuthService()

auth_service_dependency = Annotated[AuthService, Depends(get_auth_service)]

@app.get("/secure_data")
def get_secure_data(token: str, auth_service: auth_service_dependency):
    if auth_service.authenticate(token):
        return {"data": "Datos seguros"}