def generate_agent_reply(conversation_history):
    """
    conversation_history: list of previous messages (strings)
    """

    last_message = conversation_history[-1].lower()

    if "upi" in last_message:
        return "I tried sending money but it failed. Can you please share bank account details?"

    if "account" in last_message:
        return "I’m confused with the details. Can you also share IFSC code?"

    if "link" in last_message:
        return "The link is not opening properly. Can you please resend it?"

    if "win" in last_message or "prize" in last_message:
        return "Thank you. What is the process to receive the amount?"

    return "Okay, please guide me step by step."