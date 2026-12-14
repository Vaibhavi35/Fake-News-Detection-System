# Fake News Detection System - Initial Prototype
print("Welcome to Fake News Detection System")

def check_news(headline):
    if "shocking" in headline.lower() or "miracle" in headline.lower():
        return "Likely Fake"
    return "Likely Real"

print(check_news("Breaking: Scientists discover new planet"))
print("Model loaded successfully")