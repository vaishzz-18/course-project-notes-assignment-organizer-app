import argparse, math, torch
import torch.nn as nn
import torch.nn.functional as F
from torch.utils.data import DataLoader
from torchvision import datasets,transforms
from torchvision.utils import save_image
class TimeEmbedding(nn.Module):
 def __init__(self,d):
  super().__init__(); self.d=d; self.net=nn.Sequential(nn.Linear(d,d*4),nn.SiLU(),nn.Linear(d*4,d))
 def forward(self,t):
  h=self.d//2; f=torch.exp(torch.arange(h,device=t.device)*(-math.log(10000)/max(h-1,1)))
  e=t.float()[:,None]*f[None,:]; e=torch.cat([e.sin(),e.cos()],1)
  if e.shape[1]<self.d: e=F.pad(e,(0,self.d-e.shape[1]))
  return self.net(e)
class Block(nn.Module):
 def __init__(self,ci,co,td):
  super().__init__(); self.c1=nn.Conv2d(ci,co,3,padding=1); self.c2=nn.Conv2d(co,co,3,padding=1)
  self.n1=nn.GroupNorm(8,co); self.n2=nn.GroupNorm(8,co); self.te=nn.Linear(td,co)
  self.skip=nn.Conv2d(ci,co,1) if ci!=co else nn.Identity()
 def forward(self,x,t):
  h=F.silu(self.n1(self.c1(x))); h=h+self.te(t)[:,:,None,None]
  return F.silu(self.n2(self.c2(h)))+self.skip(x)
class UNet(nn.Module):
 def __init__(self,b=32):
  super().__init__(); td=b*4; self.time=TimeEmbedding(td); self.i=Block(1,b,td)
  self.down=nn.Conv2d(b,b*2,4,2,1); self.mid=Block(b*2,b*2,td)
  self.up=nn.ConvTranspose2d(b*2,b,4,2,1); self.outb=Block(b*2,b,td); self.out=nn.Conv2d(b,1,1)
 def forward(self,x,t):
  te=self.time(t); a=self.i(x,te); h=self.mid(self.down(a),te)
  return self.out(self.outb(torch.cat([self.up(h),a],1),te))
class Diffusion:
 def __init__(self,T,device):
  self.T=T; self.beta=torch.linspace(1e-4,.02,T,device=device); self.alpha=1-self.beta; self.abar=torch.cumprod(self.alpha,0)
 def q(self,x,t,e):
  a=self.abar[t][:,None,None,None]; return a.sqrt()*x+(1-a).sqrt()*e
 @torch.no_grad()
 def sample(self,model,n=16):
  x=torch.randn(n,1,28,28,device=self.beta.device)
  for i in reversed(range(self.T)):
   t=torch.full((n,),i,device=x.device,dtype=torch.long); eps=model(x,t)
   b=self.beta[i]; a=self.alpha[i]; ab=self.abar[i]
   mean=(x-b/(1-ab).sqrt()*eps)/a.sqrt(); x=mean+b.sqrt()*torch.randn_like(x) if i else mean
  return x
def main():
 p=argparse.ArgumentParser(); p.add_argument("--epochs",type=int,default=1); p.add_argument("--steps",type=int,default=200); a=p.parse_args()
 dev="cuda" if torch.cuda.is_available() else "cpu"
 tf=transforms.Compose([transforms.ToTensor(),transforms.Lambda(lambda x:2*x-1)])
 ds=datasets.MNIST("data",train=True,download=True,transform=tf); dl=DataLoader(ds,batch_size=64,shuffle=True,drop_last=True)
 model=UNet().to(dev); opt=torch.optim.Adam(model.parameters(),lr=2e-4); diff=Diffusion(a.steps,dev)
 for ep in range(a.epochs):
  total=0
  for x,_ in dl:
   x=x.to(dev); t=torch.randint(0,a.steps,(len(x),),device=dev); eps=torch.randn_like(x)
   loss=F.mse_loss(model(diff.q(x,t,eps),t),eps); opt.zero_grad(); loss.backward(); opt.step(); total+=loss.item()
  print("epoch",ep+1,"mean loss",total/len(dl))
 model.eval(); save_image((diff.sample(model).clamp(-1,1)+1)/2,"samples.png",nrow=4); torch.save(model.state_dict(),"ddpm_mnist.pt")
if __name__=="__main__": main()
