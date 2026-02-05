from extract_intelligence import extract_intelligence

conversation = """
Scammer: Your account is blocked.
Scammer: Share amount to 987654321012
Scammer: UPI id is fraud@upi
Scammer: Login here http://fakebank.com
"""

print("Conversation text:")
print(conversation)

intel = extract_intelligence(conversation)

print("\nExtracted Intelligence:")
print(intel)