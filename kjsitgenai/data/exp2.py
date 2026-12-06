
import torch

# Sample tokens
tokens = ["Soil", "Temperature", "Rainfall", "Irrigation"]

# Create sample input values
x = torch.tensor([
    [1.0, 0.0],
    [0.0, 1.0],
    [1.0, 1.0],
    [0.5, 0.5]
])

# Create Query, Key and Value
Q = x
K = x
V = x

# Calculate attention scores
scores = torch.matmul(Q, K.T)

# Apply softmax
attention = torch.softmax(scores, dim=1)

# Calculate final output
output = torch.matmul(attention, V)

print("Tokens:", tokens)
print("\nAttention Weights:")
print(attention)

print("\nSelf Attention Output:")
print(output)
