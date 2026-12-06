
import torch
import torch.nn as nn
import matplotlib.pyplot as plt

# Generate images locally
x = torch.rand(50, 784)

# VAE Model
class VAE(nn.Module):
    def __init__(self):
        super().__init__()

        self.encoder = nn.Linear(784, 128)
        self.mu = nn.Linear(128, 20)
        self.logvar = nn.Linear(128, 20)

        self.decoder = nn.Sequential(
            nn.Linear(20, 128),
            nn.ReLU(),
            nn.Linear(128, 784),
            nn.Sigmoid()
        )

    def forward(self, x):
        h = torch.relu(self.encoder(x))

        mu = self.mu(h)
        logvar = self.logvar(h)

        # Reparameterization
        z = mu + torch.randn_like(mu) * torch.exp(0.5 * logvar)

        return self.decoder(z), mu, logvar


# Create model
model = VAE()
optimizer = torch.optim.Adam(model.parameters(), lr=0.001)

# Training
for epoch in range(10):
    output, mu, logvar = model(x)

    # Reconstruction and KL loss
    loss1 = nn.functional.binary_cross_entropy(
        output, x, reduction='sum'
    )

    loss2 = -0.5 * torch.sum(
        1 + logvar - mu.pow(2) - logvar.exp()
    )

    loss = loss1 + loss2

    optimizer.zero_grad()
    loss.backward()
    optimizer.step()

    print("Epoch:", epoch+1, "Loss:", loss.item())

# Display reconstructed image
plt.imshow(output[0].detach().reshape(28, 28), cmap='gray')
plt.title("Reconstructed Image")
plt.show()
