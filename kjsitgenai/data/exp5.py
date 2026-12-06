
# One-Shot Prompting: Heatwave Monitoring

# One sample question and answer
sample_q = "What is a heatwave?"
sample_a = "A heatwave is a period of extremely high temperature."

print("Sample Question:", sample_q)
print("Sample Answer:", sample_a)

# Accept a new question
question = input("\nAsk a question about heatwaves: ").lower()

# Generate answer using predefined knowledge
if "temperature" in question:
    answer = "High temperature indicates possible heatwave conditions."

elif "prediction" in question:
    answer = "Heatwaves can be predicted using temperature forecasts."

elif "warning" in question:
    answer = "Issue an early warning and advise people to stay indoors."

elif "monitoring" in question:
    answer = "Monitor temperature regularly using weather sensors."

else:
    answer = "Stay hydrated and avoid direct sunlight during extreme heat."

print("\nGenerated Answer:", answer)
