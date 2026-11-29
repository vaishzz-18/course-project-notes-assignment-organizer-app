import torch
import torch.nn as nn
# Incomplete DDPM attempt
model=nn.Sequential(nn.Conv2d(1,16,3,padding=1),nn.ReLU(),nn.Conv2d(16,1,3,padding=1))
optimizer=torch.optim.Adam(model.parameters())
# TODO: timestep embeddings
# TODO: U-Net encoder, decoder and skip connections
# TODO: forward diffusion and reverse sampling
# TODO: MNIST training and FID evaluation
