import pyttsx3

engine = pyttsx3.init()
engine.setProperty('rate', 400)


greeting_text = "HELLO ! My name is Shoppie. I'm your virtual assistant. How can I help you? "
print("Shoppie: ", greeting_text)
engine.say(greeting_text)
engine.runAndWait()

try:
    name = input("Enter you name here: ")
    print(f"{name} ,Nice talking to you ! Let's get started !")
except:
    name = "User"


while True:
    user_input = input("You: ")

    if any(word in user_input.lower() for word in ["quit", "bye", "goodbye", "thank you", "thanks"]):
        response = "See you later! Take care."
        print("Shoppie:", response)
        
        break

    elif any(word in user_input.lower() for word in ["hello", "hi", "hey"]):
        response = " Hello! How can I help you today?"
        print("Shoppie:", response)
    
    elif any(word in user_input.lower() for word in ["place an order"]):
        response = "You can place an order directly on our website or contact our support team for assistance."
        print("Shoppie: ", response)
    
    elif any(word in user_input.lower() for word in ["home delivery"]):
        response = "Yes, we offer home delivery. Delivery charges may apply depending on your location."
        print("Shoppie: ", response)
    
    elif any(word in user_input.lower() for word in ["delivery charges", "charges"]):
        response = "Delivery charges vary by location and order size. Can you provide your location?"
        print("Shoppie: ", response)

    elif any(word in user_input.lower() for word in ["how are you", "how's your day?"]):
        response = " I'm doing great, thanks for asking! How about you?"
        print("Shoppie:", response)
    
    elif any(word in user_input.lower() for word in ["delivery time", "time"]):
        response = "Delivery usually takes 3-7 business days depending on your location."
        print("Shoppie: ", response)
    
    elif any(word in user_input.lower() for word in ["payment method", "payment"]):
        response = "We accept credit/debit cards, PayPal, and cash on delivery in some areas."
        print("Shoppie: ", response)
    
    elif any(word in user_input.lower() for word in ["contact method", "contact"]):
        response = "You can contact our customer support at support@shoppie.com or call 123-456-7890."
        print("Shoppie: ", response)
    
    elif any(word in user_input.lower() for word in ["in stock", "is available"]):
        response = "Let me check that for you. You will get a message in short"
        print("Shoppie: ", response)
    
    elif any(word in user_input.lower() for word in ["discount"]):
        response = "Yes! We offer seasonal discounts and promotions. Check our website for current offers."
        print("Shoppie: ", response)
      
    else:
        response = "I'm sorry, I didn't understand that. Try saying hello or asking how I am!"
        print("Shoppie:", response)


print("")
print("Shoppie session ended. Thank you")
engine.say("Shoppie session ended. Thank you!")
engine.runAndWait()
