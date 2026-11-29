import numpy as np
import matplotlib.pyplot as plt
def make_schedule(kind,n=1000,start=.0001,end=.02):
    if kind=="linear": return np.linspace(start,end,n)
    if kind=="quadratic": return np.linspace(np.sqrt(start),np.sqrt(end),n)**2
    if kind=="cosine":
        s=.008; t=np.linspace(0,n,n+1)/n
        abar=np.cos(((t+s)/(1+s))*np.pi/2)**2; abar=abar/abar[0]
        return np.clip(1-abar[1:]/abar[:-1],1e-8,.999)
    raise ValueError(kind)
def add_noise(image,t,betas,noise=None):
    if noise is None: noise=np.random.normal(size=image.shape)
    abar=np.cumprod(1-betas)[t]
    return np.sqrt(abar)*image+np.sqrt(1-abar)*noise
def calculate_snr(betas):
    abar=np.cumprod(1-betas); return abar/(1-abar+1e-12)
def demo():
    image=np.zeros((64,64)); image[16:48,16:48]=1
    names=["linear","cosine","quadratic"]
    fig,axes=plt.subplots(3,4,figsize=(12,8))
    for r,name in enumerate(names):
        beta=make_schedule(name)
        for c,step in enumerate([0,100,400,900]):
            axes[r,c].imshow(add_noise(image,step,beta),cmap="gray")
            axes[r,c].set_title(f"{name}, t={step}"); axes[r,c].axis("off")
    plt.tight_layout(); plt.savefig("diffusion_examples.png"); plt.close()
    for name in names: plt.plot(calculate_snr(make_schedule(name)),label=name)
    plt.yscale("log"); plt.legend(); plt.savefig("snr.png")
if __name__=="__main__": demo()
