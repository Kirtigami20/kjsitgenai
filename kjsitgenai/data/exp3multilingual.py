
# Offline Multilingual QA System for Sugarcane Irrigation

# Predefined knowledge base
answers = {
    "water": [
        "Sugarcane needs sufficient water for growth.",
        "गन्ने को वृद्धि के लिए पर्याप्त पानी चाहिए।",
        "उसाच्या वाढीसाठी पुरेसे पाणी आवश्यक आहे।"
    ],

    "drip": [
        "Drip irrigation saves water.",
        "ड्रिप सिंचाई से पानी बचता है।",
        "ठिबक सिंचनामुळे पाण्याची बचत होते।"
    ],

    "stages": [
        "Irrigation is important during germination and growth.",
        "अंकुरण और वृद्धि के समय सिंचाई जरूरी है।",
        "उगवण आणि वाढीच्या काळात सिंचन महत्त्वाचे आहे।"
    ]
}

print("SUGARCANE IRRIGATION QA SYSTEM")
print("1. English 2. Hindi 3. Marathi")

choice = int(input("Select language: "))

question = input("Enter your question: ").lower()

if "water" in question or "पानी" in question or "पाणी" in question:
    key = "water"

elif "drip" in question or "ड्रिप" in question or "ठिबक" in question:
    key = "drip"

elif "stage" in question or "अंकुरण" in question or "उगवण" in question:
    key = "stages"

else:
    key = None

if key:
    print("Answer:", answers[key][choice-1])
else:
    print("Answer not found in knowledge base.")
