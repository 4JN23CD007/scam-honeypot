def detect_scam(message: str):
    message = message.lower()

    scam_keywords = [
        "win", "prize", "lottery", "urgent",
        "click", "verify", "account", "bank",
        "upi", "payment", "reward", "link"
    ]

    score = 0
    matched_words = []

    for word in scam_keywords:
        if word in message:
            score += 1
            matched_words.append(word)

    if score >= 2:
        return {
            "is_scam": True,
            "scam_type": "Financial Fraud",
            "confidence": round(min(0.6 + score * 0.1, 0.95), 2),
            "matched_keywords": matched_words
        }

    return {
        "is_scam": False,
        "scam_type": None,
        "confidence": 0.3,
        "matched_keywords": matched_words
    }