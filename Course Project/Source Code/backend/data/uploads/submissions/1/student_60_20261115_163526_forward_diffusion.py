import numpy as np
# Incomplete test submission
betas=np.linspace(.0001,.02,1000)
def add_noise(image,t):
    noise=np.random.randn(*image.shape)
    return image+betas[t]*noise
# TODO: cosine and quadratic schedules
# TODO: closed-form reparameterization
# TODO: SNR plots and mathematical derivation
