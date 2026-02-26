from fastapi import FastAPI
from pydantic import BaseModel
import smtplib
from email.message import EmailMessage
import os

app = FastAPI()
SMTP_HOST = os.getenv('SMTP_HOST', 'localhost')
SMTP_USER = os.getenv('SMTP_USER', '')
SMTP_PASS = os.getenv('SMTP_PASS', '')

class OnboardingRequest(BaseModel):
    client_email: str
    client_name: str
    package: str
    project_type: str

@app.post("/onboarding/start")
def start_onboarding(req: OnboardingRequest):
    # Send welcome email
    steps = {
        "email_sent": False,
        "slack_invite_sent": False,
        "kickoff_scheduled": False,
        "documents_prepared": False
    }

    # Simulate sending welcome email
    steps["email_sent"] = True

    return {
        "client": req.client_name,
        "package": req.package,
        "onboarding_steps": steps,
        "status": "started"
    }

@app.get("/onboarding/status/{client_id}")
def get_onboarding_status(client_id: str):
    return {
        "client_id": client_id,
        "steps_completed": 2,
        "steps_total": 4,
        "status": "in_progress"
    }