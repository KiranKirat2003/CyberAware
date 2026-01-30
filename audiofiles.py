from gtts import gTTS

scripts = [
    "Hello, this is Officer Ryan from your local police department. We’ve detected illegal activity linked to your national ID. If you don’t pay a five thousand rupee fine immediately, an arrest warrant will be issued. Please confirm your address and bank account number.",
    "Hi, this is your bank’s fraud detection team. We noticed a login attempt from a new location. This is only an alert—no action is required if it was you. If not, please log in to your bank app and review recent activity.",
    "Hi! I’m calling from Visa security. Your card ending in four three two one was used for a ten thousand rupee transaction. To block it, please confirm your card’s CVV number and expiry date.",
    "Hello, this is Anjali from TechCorp. I’m just confirming your interview tomorrow at eleven A M. It’ll be virtual—please check your email for the Zoom link. See you soon!",
    "Hello, this is Priya from ABC Bank. Your account will be frozen due to incomplete KYC details. To avoid disruption, please confirm your Aadhaar number and full debit card PIN. This is an urgent request. Thank you for your cooperation."
]

for i, text in enumerate(scripts, 1):
    tts = gTTS(text)
    tts.save(f"audio{i}.mp3")
