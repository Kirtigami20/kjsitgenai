
# Program to identify heatwave days

temperatures = [32, 38, 42, 35, 40, 45, 30]

threshold = 40

print("Heatwave Days:")

for i in range(len(temperatures)):
    if temperatures[i] >= threshold:
        print("Day", i + 1, ":", temperatures[i], "°C - Heatwave")
    else:
        print("Day", i + 1, ":", temperatures[i], "°C - Normal")
