import sys; sys.path.insert(0,'scripts')
from lapis import *
D='/tmp/claude-0/s/205987296872/scratchpad/'
def rosa(c,M,t=(0,0,0),k=1.,seed=1):
    r=np.random.default_rng(seed); GA=2.39996
    for i in range(26):
        f=i/25; c.add(petala(comp=.55+.62*f,larg=.24+.42*f,abre=.03+.55*f**1.3,curva_=.15+1.25*f**1.5,copo=.95-.5*f,ponta=.62,onda=.015+.05*f,seed=seed*50+i,r0=.02+.13*f,base=.35),M@rz(i*GA+r.normal(0,.12)),t,k)
c=Cena(330,450,430); M=rx(-.75); rosa(c,M); c.render()
a=compor([(lapis(c.T,c.th,.25),GRAF),(c.contorno(.7),GRAF)]); salvar(a,D+'rosa.png')
c=Cena(300,450,400); M=rx(-.35)@ry(.25)
for j in range(2):
    for i in range(18): c.add(petala(1.05-.08*j,.13,1.25-.25*j,.35,.3,ponta=.75,base=.2,seed=i+40*j,r0=.2,nerv=.006),M@rz(i*2*np.pi/18+.17*j))
c.add(esfera((0,0,.02),.28,esc=(1,1,.5)),M,tom=.25); c.render()
salvar(compor([(lapis(c.T,c.th,.1),GRAF),(c.contorno(.7),GRAF)]),D+'marg.png')
