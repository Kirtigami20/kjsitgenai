
from sklearn.tree import DecisionTreeClassifier

# Dataset: Temperature, Humidity, Duration, Bug Severity
X = [
    [30, 40, 2],
    [35, 50, 3],
    [40, 60, 5],
    [45, 70, 6],
    [32, 45, 2],
    [42, 65, 5]
]

y = ["Low", "Low", "Medium", "High", "Low", "High"]

# Train model
model = DecisionTreeClassifier()
model.fit(X, y)

# Accept input
temp = float(input("Enter Temperature: "))
humidity = float(input("Enter Humidity: "))
duration = float(input("Enter Heatwave Duration (days): "))

# Predict severity
result = model.predict([[temp, humidity, duration]])

print("Predicted Bug Severity:", result[0])
