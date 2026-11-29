import torch
import torch.nn as nn
import torch.nn.functional as F
from torchvision import datasets,transforms
from torch.utils.data import DataLoader
class SmallDenoiser(nn.Module):
 def __init__(self,width=32):
  super().__init__(); self.net=nn.Sequential(nn.Conv2d(1,width,3,padding=1),nn.ReLU(),nn.Conv2d(width,width,3,padding=1),nn.ReLU(),nn.Conv2d(width,1,3,padding=1))
 def forward(self,x,t): return self.net(x)
def make_schedule(steps=200):
 beta=torch.linspace(1e-4,.02,steps); alpha=1-beta
 return beta,alpha,torch.cumprod(alpha,0)
def train():
 dev="cuda" if torch.cuda.is_available() else "cpu"
 ds=datasets.MNIST("data",train=True,download=True,transform=transforms.ToTensor())
 dl=DataLoader(ds,batch_size=64,shuffle=True); model=SmallDenoiser().to(dev); opt=torch.optim.Adam(model.parameters(),lr=1e-3)
 beta,alpha,abar=[v.to(dev) for v in make_schedule()]
 for epoch in range(1):
  for x,_ in dl:
   x=x.to(dev)*2-1; t=torch.randint(0,len(beta),(len(x),),device=dev); eps=torch.randn_like(x)
   at=abar[t,None,None,None]; xt=at.sqrt()*x+(1-at).sqrt()*eps
   loss=F.mse_loss(model(xt,t),eps); opt.zero_grad(); loss.backward(); opt.step()
 torch.save(model.state_dict(),"small_ddpm.pt")
if __name__=="__main__": train()
