import numpy as np
import matplotlib.pyplot as plt
def schedule(kind,T=1000):
    start,end=1e-4,0.02
    if kind=="linear": return np.linspace(start,end,T)
    if kind=="quadratic": return np.linspace(np.sqrt(start),np.sqrt(end),T)**2
    if kind=="cosine":
        s=.008; t=np.linspace(0,T,T+1)/T
        ab=np.cos(((t+s)/(1+s))*np.pi/2)**2; ab=ab/ab[0]
        return np.clip(1-ab[1:]/ab[:-1],1e-8,.999)
    raise ValueError(kind)
def forward(x0,t,betas,noise=None):
    if noise is None: noise=np.random.randn(*x0.shape)
    ab=np.cumprod(1-betas)[t]
    return np.sqrt(ab)*x0+np.sqrt(1-ab)*noise
def snr(b):
    ab=np.cumprod(1-b); return ab/np.maximum(1-ab,1e-12)
def main():
    y,x=np.mgrid[-1:1:64j,-1:1:64j]
    x0=np.exp(-5*(x*x+y*y))*np.cos(8*x)*np.sin(8*y)
    schedules={n:schedule(n) for n in ["linear","cosine","quadratic"]}
    fig,ax=plt.subplots(3,6,figsize=(15,7))
    for r,(name,b) in enumerate(schedules.items()):
        for c,t in enumerate([0,100,250,500,750,999]):
            ax[r,c].imshow(forward(x0,t,b),cmap="gray",vmin=-1,vmax=1)
            ax[r,c].set_title(f"{name}, t={t}"); ax[r,c].axis("off")
    plt.tight_layout(); plt.savefig("forward_grid.png"); plt.close()
    for n,b in schedules.items(): plt.plot(snr(b),label=n)
    plt.yscale("log"); plt.xlabel("Timestep"); plt.ylabel("SNR"); plt.legend()
    plt.savefig("snr.png")
if __name__=="__main__": main()
