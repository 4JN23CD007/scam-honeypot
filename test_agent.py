from agent import generate_agent_reply

conversation = ["You won prize", "Send money to abc@upi"]

reply = generate_agent_reply(conversation)
print("Agent reply:", reply)