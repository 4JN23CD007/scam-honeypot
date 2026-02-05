import re

def extract_intelligence(messages):
    bank_accounts = re.findall(r'\b\d{9,18}\b', messages)
    upi_ids = re.findall(r'\b[\w.-]+@[\w.-]+\b', messages)
    urls = re.findall(r'https?://\S+|www\.\S+', messages)

    return {
        "bank_accounts": list(set(bank_accounts)),
        "upi_ids": list(set(upi_ids)),
        "phishing_urls": list(set(urls))
    }