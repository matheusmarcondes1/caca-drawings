"""Flores coloridas do jardim, capa e ícones. Uso: python3 scripts/marca.py [nome ...]"""
import sys; sys.path.insert(0,'scripts')
from desenhos import *
H=lambda *a:np.array([[int(x[i:i+2],16) for i in(1,3,5)] for x in a],float)
PAL=dict(lilas=H('#fbf5ff','#d3b7f2','#8d5cc4','#421c6b'),roxo=H('#dcbcff','#a06adb','#5f2c97','#2a0f4a'),branco=H('#ffffff','#eadcf8','#b79ad9','#5d3b85'),malva=H('#ffeefb','#e6b3dc','#a8609f','#4d1f52'),ouro=H('#fff3cf','#eccb78','#bf8d33','#6b4413'),folha=H('#b7a9cf','#7d6aa0','#48356d','#22143d'))
def cor(T,p): 
    x=np.clip(T,0,1)*3; i=np.clip(x.astype(int),0,2); f=(x-i)[...,None]; return p[i]*(1-f)+p[i+1]*f
class Jar(Cena):
    def __init__(s,*a): super().__init__(*a); s.mat=[]
    def usa(s,m,fn,*a,**k):
        n=len(s.m); fn(s,*a,**k)
        for P,*_ in s.m[n:]: s.mat.append('ouro' if (P.shape[0]<=40 and m!='folha') else m)
    def pinta(s,arq,tam=520,cont=.75,**k):
        s.render(**k); q=lapis(s.T*.92+.03,s.th,.35); out=np.zeros((N,N,3)); mats=np.array(s.mat)
        for m in set(s.mat):
            sel=np.isin(s.ID,np.nonzero(mats==m)[0]); out[sel]=cor(q,PAL[m])[sel]
        ct=s.contorno(cont)[...,None]; out=out*(1-ct)+np.array([36,14,60.])*ct; al=np.clip(G(s.m_.astype(float),.7)*1.15,0,1)
        im=Image.fromarray(np.dstack([np.clip(out,0,255),al*255]).astype('uint8'),'RGBA')
        if tam: im=im.resize((tam,tam),Image.LANCZOS)
        im.save(arq,quality=84,method=6); return im
def haste(c,x=0,y=-.1): 
    ramo(c,[(x,y,-.7),(x+.06,-1.,-.6),(-.03,-2.2,-.6)],.042,.25); fo(c,(.04,-1.1,-.55),.5,.8,1,larg=.28); fo(c,(.0,-1.35,-.55),2.6,.75,2,larg=.28)
def simples(m,f,M,esc=255,cy=330,**kw):
    def go(nome): c=Jar(esc,450,cy); c.usa('folha',haste); c.usa(m,f,M,**kw); c.pinta(f'public/jardim/{nome}.webp')
    return go
def f_dalia(c,M,seed=1,n=78):
    for i in range(n): f=i/(n-1); c.add(petala(.35+.68*f,.085+.075*f,.05+1.35*f,.1+.1*f,1.1,ponta=.7,cheia=1.,base=.3,seed=i,r0=.02+.1*f),M@rz(i*GA))
def f_estrela(c,M,seed=1):
    for j in range(2):
        for i in range(3): c.add(petala(1.05,.27,1.15-.12*j,.2,.35,ponta=.75,cheia=.8,base=.2,seed=i,r0=.06,nerv=.01),M@rz(i*2*PI/3+PI/3*j))
    miolo(c,M,(0,0,0),1,.13,40)
    for i in range(6): a=i*PI/3+.5; c.add(esfera((.3*np.cos(a),.3*np.sin(a),.25),.06,8,10,(1,.6,.6)),M,tom=.2)
def f_violeta(c,M,seed=1):
    for i,(a,l,q) in enumerate([(PI/2-.42,.5,1.),(PI/2+.42,.5,1.),(-.1,.42,.9),(PI+.1,.42,.9),(-PI/2,.62,1.)]): c.add(petala(q,l,1.2,.3,.25,ponta=.36,cheia=1.1,base=.15,onda=.03,seed=i,r0=.05,nerv=.008),M@rz(a),(0,0,.05*i),uvtom=lambda u,v:.45*np.exp(-((u-.15)/.18)**2)*np.abs(np.cos(v*9))**2)
    c.add(esfera((0,0,.3),.1,12,14),M,tom=.1)
def f_maracuja(c,M,seed=1):
    for j in range(2):
        for i in range(5): c.add(petala(1.05,.26,1.3-.08*j,.15,.4,ponta=.6,cheia=.8,base=.3,seed=i,r0=.12,nerv=.006),M@rz(i*2*PI/5+PI/5*j))
    for i in range(80): a=i*2*PI/80; q=.72; c.add(girar(tubo([(.2*np.cos(a),.2*np.sin(a),.12),(q*.6*np.cos(a),q*.6*np.sin(a),.26),(q*np.cos(a+.05),q*np.sin(a+.05),.24)],[.014,.012,.006],6,45),M),tom=.35+.25*(i%2))
    c.add(girar(tubo([(0,0,.05),(0,0,.45),(0,0,.6)],.045,8,20),M),tom=.1)
    for i in range(5): a=i*2*PI/5; c.add(esfera((.24*np.cos(a),.24*np.sin(a),.48),.07,8,10,(1.3,.8,.5)),M,tom=.1)
def alav(nome):
    c=Jar(255,450,330); r=R(3)
    def fl(c):
        for q in curvas:
            p=curva(q,60)
            for i in range(17):
                f=i/16; o=p[int(59-f*28)]; w=.03+.075*np.sin(PI*min(f*.8+.15,1))
                for j in range(5): a=j*2*PI/5+i*.6; e=esfera(o+np.array([np.cos(a)*w,0,np.sin(a)*w]),.055+.02*f,41,14,(.8,1.35,.8)); c.add(e,tom=.12*r.random())
    curvas=[[(0,-2.2,0),(-.2,-.8,0),(-.75,.65,0)],[(0,-2.2,0),(-.05,-.7,0),(-.3,1.,0)],[(0,-2.2,0),(.05,-.7,0),(.2,1.12,0)],[(0,-2.2,0),(.2,-.8,0),(.72,.72,0)]]
    c.usa('folha',lambda c:[ramo(c,q,.02,.2) for q in curvas]+[fo(c,(0,-1.9,-.2),a,1.1,i,larg=.08) for i,a in enumerate([.9,2.2,.45,2.7])]); c.usa('lilas',fl); c.pinta(f'public/jardim/{nome}.webp')
def adente(nome):
    c=Jar(255,450,330); r=R(5); c.usa('folha',lambda c:(ramo(c,[(0,0,-.1),(.06,-1.,-.1),(-.03,-2.2,-.1)],.035,.2),fo(c,(-.02,-1.9,-.2),.6,1.1,1,larg=.14),fo(c,(-.02,-1.9,-.2),2.5,1.1,2,larg=.14)))
    def tuf(c):
        for i in range(170):
            z=1-2*(i+.5)/170; a=i*GA; q=np.sqrt(1-z*z); d=np.array([q*np.cos(a),q*np.sin(a),z]); o=d*.72; c.add(tubo([d*.1,d*.4,o],.006,5,45))
            t=np.cross(d,[.3,.5,.8]); t/=np.linalg.norm(t); b=np.cross(d,t)
            for k in range(9): f=k*2*PI/9; e=o+d*.09+(t*np.cos(f)+b*np.sin(f))*.12; c.add(tubo([o,(o+e)/2+d*.01,e],.0055,5,45))
    c.usa('branco',tuf); c.usa('ouro',lambda c:c.add(esfera((0,0,0),.12),tom=.3)); c.pinta(f'public/jardim/{nome}.webp',ao=.15,sombra=0,difusa=.1,cont=.04)
def acerejeira(nome):
    c=Jar(255,450,470); c.usa('folha',lambda c:(ramo(c,[(-.05,-1.7,-.3),(-.12,-.9,-.3),(.1,-.2,-.3),(-.1,.6,-.3),(.05,1.4,-.3)],[.1,.075,.055,.035,.015],.4),ramo(c,[(.02,-.45,-.3),(.5,-.1,-.3),(.85,.45,-.3)],[.05,.03,.015],.4),ramo(c,[(-.02,.2,-.3),(-.5,.5,-.3),(-.85,1.0,-.3)],[.04,.025,.012],.4)))
    for i,(x,y,k,a,b) in enumerate([(.02,.3,.44,-.3,.2),(-.42,.5,.34,-.4,-.5),(.5,0,.4,-.2,.4),(.82,.55,.34,-.7,.3),(-.82,1.05,.34,-.6,-.3),(.03,1.3,.38,-.5,.1),(-.18,-.5,.34,.2,-.4)]): c.usa('malva',f_cerejeira,rx(a)@ry(b)@rz(i*.7),(x,y,.05+.02*i),k,i*7+1)
    c.pinta(f'public/jardim/{nome}.webp')
def acopo(nome):
    c=Jar(245,450,400); u=np.linspace(0,1,120)[:,None]; f=np.linspace(0,2.13*PI,120)[None]; ab=u**2.6; r=.1+.13*u+.52*ab*(1+.12*np.cos(f)); y=-1.25+1.75*u-.3*ab*np.cos(f)+.62*ab*np.maximum(-np.cos(f),0)**2.2; rr=r*(1+.03*f); S=np.stack([rr*np.sin(f)*1.05,y*np.ones_like(f),rr*np.cos(f)*.8-ab*.1*np.cos(f)],-1); M=rx(.5)@rz(-.12)
    c.usa('folha',haste,0,-.7); c.usa('branco',lambda c:c.add(S,M)); c.usa('ouro',lambda c:c.add(girar(tubo([(0,-.6,0),(.02,.1,0),(.05,.62,.0)],[.05,.07,.035],16,50),M),tom=.2)); c.pinta(f'public/jardim/{nome}.webp',ao=.4)
def abuque(nome,tam=520,vaso=True,esc=215,cy=470):
    c=Jar(esc,450,cy); 
    if vaso: c.usa('ouro',lambda c:c.add(revolucao([(.36,-1.9),(.5,-1.82),(.72,-1.35),(.62,-.9),(.36,-.62),(.42,-.45)]),rx(.18),tom=.05))
    c.usa('folha',lambda c:[fo(c,(.35*np.cos(a),.35*np.sin(a)+.35,-.9),a,1.35 if np.sin(a)>-.3 or not vaso else .95,i,larg=.32,tom=.2) for i,a in enumerate(np.arange(15)*2*PI/15+.1)])
    c.usa('lilas',f_peonia,rx(-.55)@ry(-.1),(-.08,.2,.3),.72,2,46); c.usa('malva',f_rosa,rx(-.35)@ry(.5),(.85,.0,.05),.56,3,24); c.usa('branco',f_lirio,rx(-.75)@ry(-.5),(-.82,.72,.0),.72,4); c.usa('roxo',f_iris,rx(-1.05)@ry(.1),(.12,1.32,-.35),.56,5); c.usa('roxo',f_tulipa,rx(-1.1)@ry(.5),(.92,.88,-.2),.56,6)
    for x,y,k,a,b in [(-.92,-.12,.42,-.3,-.5),(.42,.78,.34,-.6,.2),(-.42,-.42,.34,.3,-.2),(.38,-.5,.36,.4,.3),(-.36,1.18,.32,-.8,-.2)]: c.usa('branco',f_margarida,rx(a)@ry(b),(x,y,.45),k,int(x*50)+60,14)
    c.pinta(f'public/jardim/{nome}.webp',tam,ao=.55)
def icone(nome):
    c=Jar(385,450,450); M=rx(-.25)@ry(.12); c.usa('lilas',f_cerejeira,M@rz(.31),(0,.0,0),1.,3); f=c.pinta('/tmp/_i.png',0)
    fundo=np.zeros((N,N,3)); d=np.hypot(X-360,Y-300)/900; k=np.clip(d,0,1)[...,None]; fundo[:]=np.array([92,44,140.])*(1-k)+np.array([34,12,58.])*k; b=Image.fromarray(fundo.astype('uint8')).convert('RGBA'); 
    def sai(px,arq,z,redondo=False):
        im=b.copy(); g=f.resize((int(N*z),)*2,Image.LANCZOS); im.alpha_composite(g,((N-g.width)//2,(N-g.height)//2)); im=im.resize((px,px),Image.LANCZOS)
        im.convert('RGB').save(arq,optimize=True)
    I='public/icones/'; sai(192,I+'icone-192.png',.94); sai(512,I+'icone-512.png',.94); sai(512,I+'mascara-512.png',.74); sai(180,I+'apple-180.png',.88); sai(48,I+'favicon.png',1.)
    a=np.asarray(f)[...,3]; Image.fromarray(np.dstack([np.full((N,N,3),255,np.uint8),a])).resize((96,96),Image.LANCZOS).save(I+'badge.png'); f.resize((420,420),Image.LANCZOS).save('public/jardim/flor.webp',quality=86)
TI=rx(-.55)@ry(.15)
FL={'lavanda':alav,'margarida':simples('branco',f_margarida,rx(-.42)@ry(.18)),'tulipa':simples('roxo',f_tulipa,rx(-1.42)@rz(.2),285,390),'dente-de-leao':adente,'cerejeira':acerejeira,'rosacea':simples('roxo',f_dalia,rx(-.5)@ry(.1)),'nevoa':simples('ouro',f_margarida,rx(-.9)@ry(-.3),240,340),'papoula':simples('malva',f_papoula,rx(-.72)@ry(.12)),'girassol':simples('ouro',f_girassol,rx(-.38)@ry(-.2),240),'gota':simples('roxo',f_violeta,rx(-.3)@ry(.15),250),'copo-de-leite':acopo,'lotus':simples('malva',f_lotus,rx(-1.05),250,390),'hibisco':simples('malva',f_hibisco,rx(-.4)@ry(.3)),'ninfeia':simples('branco',f_lotus,rx(-.8),250,380),'vaso':simples('lilas',f_maracuja,rx(-.4)@ry(.15)),'rosa':simples('lilas',f_rosa,rx(-.78),250,360),'lirio':simples('branco',f_lirio,rx(-.62)@ry(.38),235,360),'iris':simples('roxo',f_iris,rx(-1.12),240,370),'peonia':simples('malva',f_peonia,rx(-.7),235,360),'mestre':simples('branco',f_estrela,rx(-.5)@ry(.2)),'buque':abuque,'capa':lambda n:abuque(n,0,False,250,520),'icone':icone}
if __name__=='__main__':
    for k in sys.argv[1:] or FL: FL[k](k); print(k,flush=True)
