
import torch
import torch.nn as nn
import matplotlib.pyplot as plt

# Generate sample images locally
x = torch.rand(10, 784)

# Encoder and Decoder
encoder = nn.Linear(784, 2)

decoder = nn.Sequential(
    nn.Linear(2, 128),
    nn.ReLU(),
    nn.Linear(128, 784),
    nn.Sigmoid()
)

# Train simple VAE-like model
opt = torch.optim.Adam(
    list(encoder.parameters()) +
    list(decoder.parameters()), lr=0.01
)

for epoch in range(50):
    z = encoder(x)
    output = decoder(z)

    loss = nn.functional.mse_loss(output, x)

    opt.zero_grad()
    loss.backward()
    opt.step()

print("Training Completed!")

# Display original and reconstructed images
plt.subplot(1, 2, 1)
plt.imshow(x[0].reshape(28, 28), cmap="gray")
plt.title("Original")

plt.subplot(1, 2, 2)
plt.imshow(output[0].detach().reshape(28, 28), cmap="gray")
plt.title("Reconstructed")

plt.show()

# Interpolation between two images
plt.figure(figsize=(10, 2))

for i, t in enumerate(torch.linspace(0, 1, 5)):
    z = (1-t)*encoder(x)[0] + t*encoder(x)[1]

    img = decoder(z).detach().reshape(28, 28)

    plt.subplot(1, 5, i+1)
    plt.imshow(img, cmap="gray")
    plt.axis("off")

plt.show()
