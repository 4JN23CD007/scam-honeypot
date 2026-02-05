from scam_detector import detect_scam

messages = [
    "You won a prize! Click link now",
    "Send money to abc@upi to verify",
    "Hello, how are you?",
    "Meeting is at 3 PM tomorrow"
]

for msg in messages:
    print("\nMessage:", msg)
    print(detect_scam(msg))