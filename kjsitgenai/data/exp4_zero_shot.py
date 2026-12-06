
# Zero-Shot Prompting - Urine Test Strip Reader

print("URINE TEST STRIP READER")
print("Available Tests: Glucose, Protein, pH")

question = input("Ask a question about urine test results: ").lower()

if "glucose" in question:
    color = input("Enter strip color: ").lower()

    if color == "green":
        print("Result: Glucose may be present.")
    else:
        print("Result: Glucose may be absent.")

elif "protein" in question:
    color = input("Enter strip color: ").lower()

    if color in ["green", "blue"]:
        print("Result: Protein may be present.")
    else:
        print("Result: Protein may be absent.")

elif "ph" in question:
    ph = float(input("Enter pH value: "))

    if ph < 7:
        print("Result: Acidic urine.")
    elif ph == 7:
        print("Result: Neutral urine.")
    else:
        print("Result: Alkaline urine.")

else:
    print("Test information not available.")

print("Interpretation completed.")
