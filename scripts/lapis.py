"""Motor de desenho: malha 3D de pétalas -> mapa de tom -> textura de lápis que segue a forma."""
import numpy as np
from scipy.ndimage import gaussian_filter as G, map_coordinates, zoom
from PIL import Image, ImageDraw
N=900
rng=np.random.default_rng(7)
PAPEL=np.array([251,249,254.])
GRAF=np.array([44,40,52.]); CARV=np.array([22,18,26.]); SEPIA=np.array([84,50,36.]); SANG=np.array([158,62,38.]); OURO=np.array([184,137,43.])
def fbm(n=N,o=6,s=4,r=None):
    r=r or rng; a=np.zeros((n,n))
    for i in range(o):
        k=s*2**i+3; z=zoom(r.random((k,k)),n/(k-2),order=3)[:n,:n]; a+=z/2**i
    return (a-a.min())/(a.max()-a.min())
_g=rng.random((N,N)); GRAO=G(_g,.7); GRAO=(GRAO-GRAO.mean())/GRAO.std(); GRAO2=G(rng.random((N,N)),1.6); GRAO2=(GRAO2-GRAO2.mean())/GRAO2.std()
Y,X=np.mgrid[0:N,0:N].astype(float)
def lic(th,L=16,seed=1):
    r=np.random.default_rng(seed); no=G(r.random((N,N)),.75); vx,vy=np.cos(th),np.sin(th)
    acc=no.copy(); 
    for s in(1,-1):
        x,y=X.copy(),Y.copy()
        for i in range(L):
            xi=np.clip(x.round().astype(int),0,N-1); yi=np.clip(y.round().astype(int),0,N-1)
            # sinal consistente
            x+=s*1.4*vx[yi,xi]; y+=s*1.4*vy[yi,xi]
            acc+=no[np.clip(y.round().astype(int),0,N-1),np.clip(x.round().astype(int),0,N-1)]
    acc=(acc-acc.mean())/acc.std(); return acc
def lapis(T,th=None,liso=0.,seed=1,L=16):
    """T: 0 branco..1 preto. liso: 0 traço aparente, 1 esfumado."""
    T=np.clip(T,0,1); th=np.full((N,N),-.9) if th is None else th
    h=lic(th,L,seed); h2=lic(th+.42,L,seed+9)
    tex=.62*h+.38*h2; a=(1-liso)
    t=T*(1+a*(.42*tex)+(.16+.14*a)*GRAO+.06*GRAO2)
    t+=a*T*(1-T)*.5*np.minimum(tex,0)
    return np.clip(t,0,1)*(T>.004)
def compor(camadas,papel=PAPEL):
    im=np.broadcast_to(papel,(N,N,3)).astype(float).copy()
    for t,c in camadas:
        t=np.clip(t,0,1)[...,None]; im=im*(1-t)+c*t if (c.mean()>200) else im*(1-t*(1-c/255.))
    return im
def salvar(im,p,q=80): Image.fromarray(np.clip(im,0,255).astype('uint8')).save(p,quality=q,method=6)
def linhas(polis,larg=2.2,forca=.75,tremor=.8,seed=3,cons=False):
    """Desenha polilinhas como traço de lápis. Aceita (pts) ou (pts,larg)."""
    r=np.random.default_rng(seed); S=2; im=Image.new('L',(N*S,N*S)); d=ImageDraw.Draw(im)
    for p in polis:
        w=larg
        if isinstance(p,tuple): p,w=p
        p=np.asarray(p,float); n=len(p)
        if n<2: continue
        t=np.linspace(0,1,n); wob=np.stack([np.interp(t,np.linspace(0,1,7),r.normal(0,tremor,7)) for _ in(0,1)],1); q=(p+wob)*S
        for rep in range(2 if cons else 1):
            qq=q+(r.normal(0,2.2,2) if rep else 0)
            for i in range(n-1):
                e=np.sin(np.pi*min(max(i/(n-1),.04),.96))**.35; ww=max(w*S*e,1); 
                d.line([*qq[i],*qq[i+1]],fill=int(255*min(1,.55+.45*e)),width=int(round(ww)))
                if ww>3: d.ellipse([qq[i][0]-ww/2,qq[i][1]-ww/2,qq[i][0]+ww/2,qq[i][1]+ww/2],fill=int(255*min(1,.55+.45*e)))
    a=np.asarray(im.resize((N,N),Image.LANCZOS))/255.
    return np.clip(a*forca*(1+.22*GRAO),0,1)
def circ(cx,cy,r,ry=None,a0=0,a1=2*np.pi,rot=0,n=90):
    t=np.linspace(a0,a1,n); x=r*np.cos(t); y=(ry or r)*np.sin(t); return np.stack([cx+x*np.cos(rot)-y*np.sin(rot),cy+x*np.sin(rot)+y*np.cos(rot)],1)
def curva(pts,n=60):
    from scipy.interpolate import CubicSpline
    p=np.asarray(pts,float); d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]; return CubicSpline(d,p)(np.linspace(0,d[-1],n))

# ---------- malha ----------
def rx(a): c,s=np.cos(a),np.sin(a); return np.array([[1,0,0],[0,c,-s],[0,s,c]])
def ry(a): c,s=np.cos(a),np.sin(a); return np.array([[c,0,s],[0,1,0],[-s,0,c]])
def rz(a): c,s=np.cos(a),np.sin(a); return np.array([[c,-s,0],[s,c,0],[0,0,1]])
def petala(comp=1.,larg=.5,abre=.6,curva_=.8,copo=.3,ponta=.5,cheia=.9,onda=0.,nonda=5,base=.12,entalhe=0.,torce=0.,seed=0,nu=90,nv=50,r0=.05,nerv=.0):
    """Pétala saindo do eixo z. abre: ângulo a partir do eixo; curva_: quanto dobra para fora; ponta: .5 redonda, 1 pontuda; cheia: onde fica a largura máxima."""
    r=np.random.default_rng(seed); u=(1-(1-np.linspace(0,1,nu))**1.9)[:,None]; v=np.linspace(-1,1,nv)[None]
    ang=abre+curva_*u**1.6; du=np.diff(u,axis=0,prepend=0)*comp
    rho=r0+np.cumsum(np.sin(ang)*du,0); z=np.cumsum(np.cos(ang)*du,0)
    pf=(u+base*.5)**cheia*np.clip(1-u,0,1)**ponta; w=larg*pf/pf.max()
    if entalhe:
        q=entalhe*comp*np.exp(-(v/.22)**2)*u**10; z=z-q*np.cos(ang); rho=rho-q*np.sin(ang)
    vv=v*w; c=copo*(vv**2)/max(larg,.01)
    fase=r.random()*6; ru=onda*np.sin(v*nonda+fase+u*3)*u**2*np.abs(v)**1.3+nerv*np.cos(v*26)*np.sin(np.pi*u)
    nx,nz=-np.cos(ang),np.sin(ang); o=np.ones((nu,nv))
    P=np.stack([(rho+(c+ru)*nx)*o,vv*o,(z+(c+ru)*nz)*o],-1)
    if torce: P=np.einsum('uij,uvj->uvi',np.stack([rz(torce*t) for t in u[:,0]]),P)
    return P
def girar(P,M): return P@M.T
def tubo(pts,r,nv=16,n=70):
    c=curva(pts,n); t=np.gradient(c,axis=0); t/=np.linalg.norm(t,axis=1)[:,None]; up=np.array([.1,.2,1.]); a=np.cross(t,up); a/=np.linalg.norm(a,axis=1)[:,None]; b=np.cross(t,a)
    r=np.interp(np.linspace(0,1,n),np.linspace(0,1,np.size(r)),np.atleast_1d(r)) if np.size(r)>1 else np.full(n,r); f=np.linspace(0,2*np.pi,nv)
    return c[:,None]+r[:,None,None]*(np.cos(f)[None,:,None]*a[:,None]+np.sin(f)[None,:,None]*b[:,None])
def esfera(c,r,nu=30,nv=40,esc=(1,1,1)):
    a=np.linspace(0,np.pi,nu)[:,None]; b=np.linspace(0,2*np.pi,nv)[None]
    return np.stack([np.sin(a)*np.cos(b)*esc[0],np.sin(a)*np.sin(b)*esc[1],np.cos(a)*np.ones_like(b)*esc[2]],-1)*r+np.asarray(c)
def revolucao(perfil,nv=160):
    p=curva(perfil,140); b=np.linspace(0,2*np.pi,nv)[None]; return np.stack([p[:,:1]*np.cos(b),p[:,1:]*np.ones_like(b),p[:,:1]*np.sin(b)],-1)
def folha(comp=1.2,larg=.3,abre=1.2,curva_=.6,seed=0,**k): return petala(comp,larg,abre,curva_,copo=-.35,ponta=.85,cheia=.8,base=.02,seed=seed,nerv=.006,**k)
class Cena:
    """Superfícies em coordenadas de tela: x direita, y para cima, z para quem olha."""
    def __init__(s,esc=300,cx=N/2,cy=N/2): s.m=[]; s.esc,s.cx,s.cy=esc,cx,cy
    def add(s,P,M=None,t=(0,0,0),k=1.,tom=0.,uvtom=None,g=None):
        if M is not None: P=girar(P,M)
        s.m.append((P*k+np.asarray(t,float),tom,uvtom,g if g is not None else len(s.m))); return s
    def render(s,luz=(-.55,.65,.6),difusa=.62,ao=.55,sombra=.35,SS=1):
        n=N; zb=np.full((n,n),-1e9); ID=np.full((n,n),-1); GR=np.full((n,n),-1); NO=np.zeros((n,n,3)); TH=np.zeros((n,n)); TO=np.zeros((n,n)); U=np.zeros((n,n)); V=np.zeros((n,n))
        for i,(P,tom,uvt,g) in enumerate(s.m):
            nu,nv=P.shape[:2]; px=np.stack([s.cx+P[...,0]*s.esc,s.cy-P[...,1]*s.esc,P[...,2]*s.esc],-1)
            m=max(np.abs(np.diff(px[...,:2],axis=0)).max(),np.abs(np.diff(px[...,:2],axis=1)).max()); f=int(np.ceil(m/.62)); f=min(max(f,1),40 if nu*nv<9000 else 14)
            uu=np.linspace(0,nu-1,(nu-1)*f+1); vv=np.linspace(0,nv-1,(nv-1)*f+1); A,B=np.meshgrid(uu,vv,indexing='ij')
            Q=np.stack([map_coordinates(px[...,k],[A,B],order=1) for k in range(3)],-1)
            du=np.gradient(P,axis=0); dv=np.gradient(P,axis=1); no=np.cross(du,dv); no/=np.linalg.norm(no,axis=-1,keepdims=True)+1e-9
            no=np.stack([map_coordinates(no[...,k],[A,B],order=1) for k in range(3)],-1); no*=np.where(no[...,2:]<0,-1,1)
            tx=map_coordinates(du[...,0],[A,B],order=1); ty=map_coordinates(-du[...,1],[A,B],order=1)
            x=Q[...,0].round().astype(int).ravel(); y=Q[...,1].round().astype(int).ravel(); z=Q[...,2].ravel(); ok=(x>=0)&(x<n)&(y>=0)&(y<n); idx=np.nonzero(ok)[0]
            o=idx[np.argsort(z[idx],kind='stable')]; xo,yo,zo=x[o],y[o],z[o]; w=zo>zb[yo,xo]; o,xo,yo,zo=o[w],xo[w],yo[w],zo[w]
            zb[yo,xo]=zo; ID[yo,xo]=i; GR[yo,xo]=g; NO[yo,xo]=no.reshape(-1,3)[o]; TH[yo,xo]=np.arctan2(ty,tx).ravel()[o]
            uf=(A/(nu-1)).ravel()[o]; vf=(B/(nv-1)*2-1).ravel()[o]; U[yo,xo]=uf; V[yo,xo]=vf; TO[yo,xo]=tom+(uvt(uf,vf) if uvt else 0)
        m=ID>=0; L=np.asarray(luz,float); L/=np.linalg.norm(L)
        lam=np.clip(NO@L,-1,1); T=difusa*(1-(lam*.5+.5))**1.15*1.5
        zz=np.where(m,zb,np.nan); base=np.nanmin(zz)-.1*s.esc; zz=np.where(m,zb,base)
        occ=np.zeros((n,n))
        for sg in(5,14,32): occ+=np.clip((G(zz,sg)-zz)/(sg*2.2),0,1)
        T+=ao*np.clip(occ/1.6,0,1)
        # sombra projetada (marcha em direção à luz)
        sh=np.zeros((n,n)); 
        for k in range(3,110,4):
            xi=np.clip(X+L[0]/max(L[2],.3)*k*.8,0,n-1).astype(int); yi=np.clip(Y-L[1]/max(L[2],.3)*k*.8,0,n-1).astype(int)
            sh=np.maximum(sh,((zz[yi,xi]-zz>k*.85+5)&m[yi,xi]).astype(float))
        T+=sombra*G(sh,5); T=np.where(m,np.clip(T+TO,0,1),0)
        e=np.zeros((n,n))
        for ax in(0,1):
            for d in(1,-1):
                j=np.roll(ID,d,ax); dz=np.roll(zz,d,ax)-zz; e=np.maximum(e,((j!=ID)&((np.abs(dz)>1.2)|(j<0)|(ID<0)))|(np.abs(dz)>9))
        e[:3]=e[-3:]=0; e[:,:3]=e[:,-3:]=0
        from scipy.ndimage import label
        lab,q=label(e,np.ones((3,3))); tam=np.bincount(lab.ravel()); tam[0]=0; e=tam[lab]>14
        s.T,s.th,s.m_,s.ID,s.z,s.sh,s.occ,s.U,s.V,s.GR=T,TH,m,ID,zz,sh,occ,U,V,GR; s.e=np.clip(G(e.astype(float),.8)*1.7,0,1)
        return s
    def contorno(s,f=.7): return np.clip(s.e*f*(.8+.5*fbm(o=3,s=5,r=np.random.default_rng(4)))*(1+.2*GRAO),0,1)
def ctx(T,cap): return cap*(1-np.exp(-T/cap*1.2)) if cap<1 else T
