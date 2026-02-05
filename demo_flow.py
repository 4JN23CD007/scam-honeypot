from scam_detector import detect_scam
from agent import generate_agent_reply

message = "You won prize send money to abc@upi"

result = detect_scam(message)

if result["is_scam"]:
    conversation = [message]
    reply = generate_agent_reply(conversation)
    print("Agent reply:", reply)
else:
    print("Normal message. No agent needed.")