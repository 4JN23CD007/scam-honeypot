from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel
from typing import Optional

# import your project files
from scam_detector import detect_scam
from agent import generate_agent_reply
from extract_intelligence import extract_intelligence

app = FastAPI()

# API KEY (as you said keep same)
API_KEY = "mysecretkey123"


# -------------------------------
# REQUEST MODEL
# -------------------------------
class MessageRequest(BaseModel):
    conversation_id: str
    message: str
    conversation_history: str = ""


# -------------------------------
# MAIN ENDPOINT
# -------------------------------
@app.post("/honeypot")
def honeypot_endpoint(
    request: MessageRequest,
    authorization: Optional[str] = Header(None)
):
    # API KEY VALIDATION
    if authorization != API_KEY:
        raise HTTPException(status_code=401, detail="Invalid API Key")

    # STEP 1 — SCAM DETECTION
    scam_detected = detect_scam(request.message)

    agent_response = ""
    extracted_data = {
        "bank_accounts": [],
        "upi_ids": [],
        "phishing_links": []
    }

    agent_activated = False

    # STEP 2 — AGENT ACTIVATION
    if scam_detected:
        agent_activated = True

        agent_response = generate_agent_reply(
            request.message,
            request.conversation_history
        )

        # STEP 3 — INTELLIGENCE EXTRACTION
        extracted_data = extract_intelligence(
            request.message + " " + agent_response
        )

    # STEP 4 — FINAL OUTPUT
    return {
        "scam_detected": scam_detected,
        "agent_activated": agent_activated,
        "response": agent_response,
        "extracted_intelligence": extracted_data
    }