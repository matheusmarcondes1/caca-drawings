"""Gera as etapas de cada aula em public/aulas/<id>-<n>.webp. Uso: python3 scripts/desenhos.py [id ...]"""
import sys,os; sys.path.insert(0,'scripts')
from lapis import *
OUT='public/aulas/'; GA=2.39996; PI=np.pi
os.makedirs(OUT,exist_ok=True)
R=lambda s:np.random.default_rng(s)
# ---------- flores ----------
def f_rosa(c,M,t=(0,0,0),k=1.,seed=1,n=30):
    r=R(seed)
    for i in range(n):
        f=i/(n-1); c.add(petala(.6+.55*f,.22+.42*f,.02+.5*f**1.3,.1+1.25*f**1.6,.9-.55*f,ponta=.42,cheia=.75,base=.5,onda=.01+.045*f,seed=seed*50+i,r0=.02+.12*f),M@rz(i*GA+r.normal(0,.12)),t,k)
def f_margarida(c,M,t=(0,0,0),k=1.,seed=1,n=16):
    r=R(seed)
    for j in range(2):
        for i in range(n): c.add(petala((1.02-.08*j)*r.uniform(.94,1.05),.155,1.4-.22*j+r.normal(0,.06),.25,.25,ponta=.4,cheia=.8,base=.35,seed=i+40*j,r0=.17,nerv=.007),M@rz(i*2*PI/n+PI/n*j+r.normal(0,.03)),t,k)
    miolo(c,M,t,k,.27,130)
def miolo(c,M,t,k,rr,n,tom=.22,alt=.5):
    c.add(esfera((0,0,.0),rr,esc=(1,1,alt)),M,t,k,tom=tom+.2)
    for i in range(n):
        q=np.sqrt((i+.5)/n); a=i*GA; x,y=rr*q*np.cos(a),rr*q*np.sin(a); z=rr*alt*np.sqrt(max(1-q*q,0))
        c.add(esfera((x,y,z),rr*1.05/np.sqrt(n)*1.5,6,8),M,t,k,tom=tom)
def f_tulipa(c,M,t=(0,0,0),k=1.,seed=1):
    for j in range(2):
        for i in range(3): c.add(petala(1.25-.03*j,.46,.72-.12*j,-1.0,.62,ponta=.62,cheia=.7,base=.5,seed=seed+i+9*j,r0=.03,nerv=.005),M@rz(i*2*PI/3+PI/3*j+.5),t,k)
def f_cerejeira(c,M,t=(0,0,0),k=1.,seed=1):
    r=R(seed)
    for i in range(5): c.add(petala(1.,.44,1.1+r.normal(0,.08),.35,.45,ponta=.42,cheia=.9,base=.12,entalhe=.13,seed=seed+i,r0=.06,onda=.03),M@rz(i*2*PI/5+r.normal(0,.05)),t,k)
    for i in range(13):
        a=i*GA; q=r.uniform(.25,.5); p=[(0,0,.02),(q*.5*np.cos(a),q*.5*np.sin(a),.3),(q*np.cos(a),q*np.sin(a),.5)]
        c.add(girar(tubo(p,.012,6,14),M),None,t,k,tom=.08); c.add(esfera(p[-1],.04,6,8),M,t,k,tom=.42)
def f_papoula(c,M,t=(0,0,0),k=1.,seed=1):
    for j in range(2):
        for i in range(2+j): c.add(petala(1.05,.82-.08*j,.95-.22*j,.35,.5,ponta=.3,cheia=.75,base=.3,onda=.085,nonda=8,seed=seed+i+5*j,r0=.05,nerv=.01),M@rz(i*2*PI/(2+j)+.7*j+.3),t,k)
    c.add(esfera((0,0,.16),.15,esc=(1,1,.9)),M,t,k,tom=.35)
    r=R(seed)
    for i in range(46):
        a=i*GA; q=r.uniform(.24,.4); z=r.uniform(.1,.24); c.add(girar(tubo([(.08*np.cos(a),.08*np.sin(a),.03),(q*.7*np.cos(a),q*.7*np.sin(a),z*.8),(q*np.cos(a),q*np.sin(a),z)],.007,5,8),M),None,t,k,tom=.7); c.add(esfera((q*np.cos(a),q*np.sin(a),z),.028,6,8),M,t,k,tom=.85)
def f_girassol(c,M,t=(0,0,0),k=1.,seed=1,n=21,sem=260):
    r=R(seed)
    for j in range(3):
        for i in range(n): c.add(petala(.74*r.uniform(.86,1.1),.15,1.5-.24*j+r.normal(0,.1),.25+r.normal(0,.2),.35,ponta=.8,cheia=.75,base=.3,seed=i+40*j,r0=.5,nerv=.01,torce=r.normal(0,.12)),M@rz(i*2*PI/n+j*.11+r.normal(0,.05)),t,k)
    miolo(c,M,t,k,.56,sem,.42,.32)
def f_lotus(c,M,t=(0,0,0),k=1.,seed=1,ab=0.):
    for j,(n,cp,ab_,cv) in enumerate([(9,1.2,1.12,.1),(8,1.18,.8,-.1),(8,1.05,.5,-.2),(6,.85,.24,-.2)]):
        for i in range(n): c.add(petala(cp,.3,ab_+ab,cv,.75,ponta=.72,cheia=.95,base=.25,seed=seed+i+20*j,r0=.13,nerv=.005),M@rz(i*2*PI/n+.36*j+.2),t,k)
    c.add(esfera((0,0,.12),.17,esc=(1,1,.8)),M,t,k,tom=.2)
def f_hibisco(c,M,t=(0,0,0),k=1.,seed=1):
    for i in range(5): c.add(petala(1.15,.5,.86,.55,.2,ponta=.36,cheia=1.25,base=.1,onda=.05,nonda=7,seed=seed+i,r0=.05,nerv=.012,torce=.18),M@rz(i*2*PI/5+.3),t,k)
    e=[(0,0,.0),(.05,.03,.5),(.16,.02,1.0),(.3,-.05,1.35)]; c.add(girar(tubo(e,[.06,.04,.035,.03],10,40),M),None,t,k,tom=.05); q=curva(e,60); r=R(seed)
    for i in range(46):
        p=q[r.integers(26,57)]; d=r.normal(size=3); d/=np.linalg.norm(d); o=p+d*.13; c.add(girar(tubo([p,(p+o)/2,o],.007,5,6),M),None,t,k,tom=.3); c.add(esfera(o,.027,6,8),M,t,k,tom=.35)
    for i in range(5):
        a=i*2*PI/5; o=q[-1]+np.array([.1*np.cos(a),.1*np.sin(a),.1]); c.add(girar(tubo([q[-1],(q[-1]+o)/2,o],.01,5,6),M),None,t,k,tom=.2); c.add(esfera(o,.038,6,8),M,t,k,tom=.45)
def f_lirio(c,M,t=(0,0,0),k=1.,seed=1):
    for j in range(2):
        for i in range(3): c.add(petala(1.35,.3+.07*j,.55-.05*j,1.35,.4,ponta=.78,cheia=.8,base=.2,onda=.035,nonda=5,seed=seed+i+7*j,r0=.04,nerv=.008),M@rz(i*2*PI/3+PI/3*j+.25),t,k)
    for i in range(6):
        a=i*2*PI/6+.5; o=np.array([.32*np.cos(a),.32*np.sin(a),.95]); c.add(girar(tubo([(0,0,.1),(.1*np.cos(a),.1*np.sin(a),.55),o],.016,7,24),M),None,t,k,tom=.1); d=np.array([-np.sin(a),np.cos(a),.2])*.09; c.add(girar(tubo([o-d,o,o+d],[.01,.034,.01],8,12),M),None,t,k,tom=.72)
    c.add(girar(tubo([(0,0,.1),(.02,0,.6),(.05,-.03,1.08)],[.02,.02,.045],8,24),M),None,t,k,tom=.12)
def f_iris(c,M,t=(0,0,0),k=1.,seed=1):
    for i in range(3): c.add(petala(1.25,.56,1.0,1.75,-.32,ponta=.36,cheia=1.15,base=.14,onda=.06,nonda=7,seed=seed+i,r0=.04,nerv=.014),M@rz(i*2*PI/3-PI/2),t,k,uvtom=lambda u,v:.4*np.exp(-((u-.32)/.2)**2)*(np.abs(np.sin(v*17))**2)+.1)
    for i in range(3): c.add(petala(1.25,.5,.42,-.75,.5,ponta=.36,cheia=1.0,base=.14,onda=.07,nonda=6,seed=seed+9+i,r0=.03,nerv=.01),M@rz(i*2*PI/3+PI/6+.1),t,k)
    for i in range(3): c.add(petala(.55,.15,.8,.5,.4,ponta=.5,base=.3,seed=i,r0=.04),M@rz(i*2*PI/3-PI/2),t,k,tom=.08)
def f_peonia(c,M,t=(0,0,0),k=1.,seed=1,n=64):
    r=R(seed)
    for i in range(n):
        f=(i/(n-1)); c.add(petala(.62+.6*f+r.normal(0,.03),.2+.42*f**1.3,.02+.95*f**1.1+r.normal(0,.05),.05+.75*f**1.8,.95-.6*f,ponta=.36,cheia=.95,base=.3,entalhe=.05*r.random(),onda=.05+.045*f,nonda=9,seed=seed*99+i,r0=.03+.12*f,nerv=.006),M@rz(i*GA+r.normal(0,.2)),t,k)
def ramo(c,pts,r=.03,tom=.18): c.add(tubo(pts,r,12,70),tom=tom)
def fo(c,t,ang,k=1.,seed=0,tom=.15,larg=.32,ab=1.35,inc=0,cv=.5,comp=1.15): c.add(folha(comp,larg,ab,cv,seed=seed,r0=0),rz(ang)@rx(inc),t,k,tom=tom)
LAT=rx(-1.32)
# ---------- etapas ----------
def grava(id,ims):
    for i,im in enumerate(ims,1): salvar(im,f'{OUT}{id}-{i}.webp',82)
    print(id,len(ims),flush=True)
def etapas(id,c,cons,cor=GRAF,cor2=None,masc2=None,liso=(.0,.35,.2),forca=1.,extra=None,papel=PAPEL,cont=.72,L=16):
    """1 construção, 2 contorno, 3 tom claro, 4 tom médio, 5 escuros e luz."""
    T=np.clip(c.T*forca,0,1); C=linhas(cons,1.6,.42,cons=True); ct=c.contorno(cont)
    def camada(t,ls,s):
        q=lapis(t,c.th,ls,s,L)
        if cor2 is None: return [(q,cor)]
        return [(q*(1-masc2),cor),(q*masc2,cor2)]
    x=extra or (lambda k:[])
    a=compor([(C,cor)],papel); b=compor([(C*.4,cor),(ct*.8,cor)]+x(2),papel)
    d=compor(camada(np.minimum(T,.24)*.9*(T>.1),liso[0],1)+[(ct*.8,cor)]+x(3),papel)
    e=compor(camada(np.minimum(T,.52),liso[1],1)+[(ct*.9,cor)]+x(4),papel)
    f=compor(camada(np.clip(T*1.12-.03,0,1),liso[2],1)+[(ct,cor)]+x(5),papel)
    grava(id,[a,b,d,e,f])
def lavanda():
    r=R(3); hastes=[]; A=[[],[],[],[]]
    for i,(x0,x1,y1) in enumerate([(430,250,150),(445,360,75),(455,470,45),(465,580,95),(475,690,185)]):
        s=curva([(x0,850),((x0*.6+x1*.4),560),(x1*.94+x0*.06,y1+170),(x1,y1)],200); hastes.append((s,2.6))
        for q in range(16):
            f=q/15; k=int(199-f*105); p=s[k]; tg=s[min(k+1,199)]-s[k-1]; tg/=np.linalg.norm(tg); nn=np.array([-tg[1],tg[0]]); tam=11+17*np.sin(PI*min(f*.85+.12,1))
            for j in np.linspace(-1,1,5):
                d=tg*.75+nn*j*1.05; d/=np.linalg.norm(d); b0=p+nn*j*tam*.34+r.normal(0,1.5,2); L=tam*r.uniform(.8,1.15)*1.25
                tr=(np.array([b0,b0+d*L*.5+nn*j*1.5,b0+d*L]),8.5 if tam>18 else 6.5); A[0 if q%2==0 else 1].append(tr)
                if j>=0 : A[2].append((np.array([b0+nn*2,b0+d*L*.35+nn*2,b0+d*L*.65+nn*2]),5))
    fl=[]
    for x,y,a,l in [(438,770,-2.35,190),(452,790,-.8,210),(442,700,-2.0,150),(462,720,-1.05,160),(446,830,-2.75,150),(462,835,-.4,150)]:
        e=curva([(x,y),(x+np.cos(a)*l*.5,y+np.sin(a)*l*.55),(x+np.cos(a)*l,y+np.sin(a)*l*.9+16)],50); fl.append((e,9))
    H=linhas(hastes,2.6,.75); T1=linhas(A[0],7,.48,1); T2=linhas(A[1],7,.5,1,5); D=linhas(A[2],5,.85,1,6); F=linhas(fl,9,.62)
    mx=np.maximum; grava('lavanda',[compor([(H*.8,GRAF)]),compor([(H,GRAF),(T1*.9,GRAF)]),compor([(H,GRAF),(mx(T1,T2),GRAF)]),compor([(H,GRAF),(1-(1-mx(T1,T2))*(1-D*.8),GRAF)]),compor([(mx(H,F),GRAF),(1-(1-mx(T1,T2))*(1-D),GRAF)])])
def margarida():
    c=Cena(285,450,330); ramo(c,[(0,-.2,-.6),(.05,-1,-.5),(-.06,-2,-.45)],.035); fo(c,(.02,-1.5,-.4),.75,.85,1); fo(c,(-.02,-1.72,-.4),2.5,.7,2)
    f_margarida(c,rx(-.42)@ry(.18)); c.render()
    cons=[circ(455,330,330,300),circ(455,322,80,72)]+[np.array([(455+80*np.cos(a),322+72*np.sin(a)),(455+325*np.cos(a),330+295*np.sin(a))]) for a in np.linspace(0,2*PI,17)[:-1]]+[curva([(455,600),(465,720),(440,890)])]
    etapas('margarida',c,cons,liso=(0,.2,.1))
def tulipa():
    c=Cena(330,450,470); ramo(c,[(0,.05,-.1),(.04,-.6,-.1),(-.03,-1.4,-.1)],.045); f_tulipa(c,rx(-1.42)@rz(.2),(0,.02,0))
    c.add(folha(1.75,.34,.3,.5,seed=1,r0=0),rx(-1.2)@rz(.15),(.02,-1.25,.05),1,tom=.1); c.add(folha(1.6,.34,.28,.6,seed=2,r0=0),rx(-1.2)@rz(2.9),(-.03,-1.28,.08),1,tom=.1); c.render()
    cons=[circ(450,255,150,205),np.array([(450,40),(450,890)]),curva([(465,870),(560,650),(700,480)]),curva([(440,870),(360,680),(250,540)])]
    etapas('tulipa',c,cons,liso=(0,.4,.25))
def dente():
    r=R(5); cx,cy=430,360; d=np.hypot(X-cx,Y-cy); fundo=np.clip(.86+.12*(d/600),0,1)*(.94+.1*fbm(s=3))
    risc=lapis(np.full((N,N),.72),np.full((N,N),-.8),0,2,24); borda=np.clip(G((np.minimum(np.minimum(X,N-X),np.minimum(Y,N-Y))+18*fbm(s=9)*2>42).astype(float),3),0,1)
    halo=np.exp(-(d/250)**2)*.34; base=(fundo-halo)*(1+.05*GRAO)
    raios=[];tufos=[];pt=[]
    for i in range(150):
        z=1-2*(i+.5)/150; a=i*GA; q=np.sqrt(1-z*z); ex,ey=q*np.cos(a),q*np.sin(a); L=205*(.95+.07*r.random()); e=np.array([cx+ex*L,cy+ey*L]); raios.append((np.array([[cx+ex*32,cy+ey*32],e]),1.5+.8*(z>0)))
        for j in range(9):
            b=np.arctan2(ey,ex)+(j-4)*.36; l=r.uniform(26,40)*(.55+.45*q if abs(z)>.7 else 1); tufos.append((np.array([e,e+l*np.array([np.cos(b),np.sin(b)])]),1.2))
        pt.append(e)
    haste=[(curva([(cx,cy+25),(cx+20,600),(cx-10,900)]),9)]; voo=[]
    for (x,y,a) in [(690,190,-.5),(770,300,-.2),(730,95,-.8),(820,170,-.4),(655,85,-.9),(835,420,.1)]:
        v=np.array([np.cos(a),np.sin(a)]); s=np.array([x,y]); e=s+v*46; voo.append((np.array([s,e]),1.7)); voo.append((np.array([s-v*13,s]),4.5))
        for j in range(11): b=a+(j-5)*.25; voo.append((np.array([e,e+30*np.array([np.cos(b),np.sin(b)])]),1.2))
    RA=linhas(raios,1.6,.8,.3); TU=linhas(tufos,1.2,.75,.4); HA=linhas(haste,9,.6,.5); VO=linhas(voo,1.4,.9,.3); mi=np.clip(1-d/34,0,1)**.5*.6
    ap=lambda t,*w:[(np.clip(t*borda*np.prod([1-x for x in w],0),0,1),CARV)]
    grava('dente-de-leao',[compor(ap(risc)),compor(ap(base)),compor(ap(base,HA,RA*.9)),compor(ap(base+mi*.4,HA,RA,TU*.95)),compor(ap(base+mi*.5,HA,RA,TU,VO,np.clip(np.exp(-(d/70)**2)*.0,0,1)))])
def cerejeira():
    c=Cena(300,450,450); g=[(-1.55,-.95,-.3),(-.9,-.55,-.25),(-.35,-.2,-.3),(.3,.12,-.25),(.8,.55,-.3),(1.4,.95,-.3)]; ramo(c,g,[.12,.1,.075,.06,.04,.02],.42)
    ramo(c,[(-.35,-.2,-.3),(-.45,.3,-.3),(-.25,.8,-.3),(-.35,1.25,-.3)],[.06,.045,.03,.015],.42); ramo(c,[(.3,.12,-.25),(.75,-.1,-.3),(1.2,-.5,-.3)],[.045,.03,.015],.42); ramo(c,[(-.9,-.55,-.25),(-1.2,-.1,-.3),(-1.3,.3,-.3)],[.05,.03,.015],.42)
    fl=[(-.32,.42,.36,-.3,.2),(.42,.3,.42,-.5,-.3),(-.7,-.35,.4,-.2,-.4),(1.0,.78,.33,-.9,.5),(.98,-.32,.32,.4,.3),(-1.22,.18,.3,-.8,-.4),(-.35,1.08,.28,-1.,.2),(0,-.12,.3,.7,.2)]
    for i,(x,y,k,a,b) in enumerate(fl): f_cerejeira(c,rx(a)@ry(b)@rz(i*.7),(x,y,.05+.02*i),k,i*7+1)
    for i,(x,y) in enumerate([(1.42,1.0),(-.42,1.36),(1.28,-.62),(-1.4,.42),(.62,.62)]): c.add(esfera((x,y,-.1),.075,16,20,(1,1.25,1)),tom=.1)
    c.render(); esc=lambda p:np.array([(450+x*300,450-y*300) for x,y,*_ in p])
    cons=[(curva(esc(g)),2.4),curva(esc([(-.35,-.2),(-.45,.3),(-.25,.8),(-.35,1.25)])),curva(esc([(.3,.12),(.75,-.1),(1.2,-.5)])),curva(esc([(-.9,-.55),(-1.2,-.1),(-1.3,.3)]))]+[circ(450+x*300,450-y*300,k*300*1.05,k*300*.92) for x,y,k,*_ in fl]
    etapas('cerejeira',c,cons,liso=(0,.3,.15))
def rosacea():
    cx=cy=450; r0=135; cs=[(0,0)]+[(np.cos(k*PI/3+PI/6),np.sin(k*PI/3+PI/6)) for k in range(6)]; todos=set()
    for i in range(-3,4):
        for j in range(-3,4):
            x=i*np.sqrt(3)/2; y=j+i*.5
            if np.hypot(x,y)<=2.01: todos.add((round(x,5),round(y,5)))
    P=lambda q:(cx+q[0]*r0,cy+q[1]*r0); dent=[np.hypot(X-P(q)[0],Y-P(q)[1])<r0 for q in sorted(todos)]; n=np.sum(dent,0)
    ext=np.hypot(X-cx,Y-cy); M=(ext<r0*3).astype(float); q=sorted(todos)
    pet=np.zeros((N,N)); th=np.zeros((N,N)); T=np.zeros((N,N))
    for i,a in enumerate(q):
        for j,b in enumerate(q):
            if j<=i or abs(np.hypot(a[0]-b[0],a[1]-b[1])-1)>.01: continue
            m=dent[i]&dent[j]; a_=np.arctan2(b[1]-a[1],b[0]-a[0]); mx,my=(np.array(P(a))+np.array(P(b)))/2; s=((X-mx)*np.cos(a_)+(Y-my)*np.sin(a_))/(r0*.5); l=(-(X-mx)*np.sin(a_)+(Y-my)*np.cos(a_))/(r0*.87)
            pet[m]=1; th[m]=a_+PI/2; T[m]=(.16+.42*np.clip(s+.35,0,1)**1.2+.3*np.abs(l)**3)[m]
    fun=M*(1-pet)*(n>0); Tf=fun*.86; anel=((ext>r0*3)&(ext<r0*3.18)).astype(float)
    C1=[circ(cx,cy,r0)]; C2=C1+[circ(*P(k),r0) for k in cs[1:]]; C3=[circ(*P(k),r0) for k in q]+[circ(cx,cy,r0*3),circ(cx,cy,r0*3.18)]
    L1,L2,L3=(linhas(k,2,.7,.3,cons=False) for k in(C1,C2,C3))
    a=lapis(T*pet,th,.25); b=lapis(Tf,np.arctan2(Y-cy,X-cx),.15,4)
    grava('rosacea',[compor([(L1,GRAF),(linhas([np.array([(cx,cy-6),(cx,cy+6)]),np.array([(cx-6,cy),(cx+6,cy)])],3,.8),GRAF)]),compor([(L2,GRAF)]),compor([(L3,GRAF)]),compor([(L3,GRAF),(a,SANG)]),compor([(L3,GRAF),(a,SANG),(b,SEPIA),(lapis(anel*.55,None,.2),SEPIA)])])
def nevoa():
    S=2; r=R(8); cam=[]
    for k,(yb,h,n,esc) in enumerate([(560,210,26,.45),(650,290,20,.7),(760,400,15,1.05),(900,560,9,1.6)]):
        im=Image.new('L',(N*S,N*S)); d=ImageDraw.Draw(im); ys=yb+18*np.sin(np.linspace(0,7,N)+k*2)+r.normal(0,2,N); d.polygon([(0,N*S)]+[(x*S,ys[x]*S) for x in range(N)]+[(N*S,N*S)],fill=255)
        for i in range(int(130*(1-.12*k))):
            x=r.uniform(-10,N+10); y=ys[int(np.clip(x,0,N-1))]; l=h*r.uniform(.12,.34); g=curva([(x,y+4),(x+r.normal(0,6),y-l*.6),(x+r.normal(0,16*esc),y-l)],14); d.line([tuple(p*S) for p in g],fill=255,width=int(max(2,3*esc)))
        for i in range(n):
            x=(i+r.uniform(.2,.8))*N/n; y=ys[int(np.clip(x,0,N-1))]; l=h*r.uniform(.42,.98); tx=x+r.normal(0,22*esc); g=curva([(x,y+5),(x+r.normal(0,7*esc),y-l*.55),(tx,y-l)],30); d.line([tuple(p*S) for p in g],fill=255,width=int(max(2,3.4*esc))); t=r.integers(0,4); q=15*esc*r.uniform(.85,1.2); hx,hy=tx*S,(y-l)*S; q*=S
            if t==0:
                for a in np.linspace(0,2*PI,14)[:-1]: ex,ey=hx+np.cos(a)*q*1.25,hy+np.sin(a)*q*.62; d.line([(hx,hy),(ex,ey)],fill=255,width=int(q*.3)); d.ellipse([ex-q*.15,ey-q*.15,ex+q*.15,ey+q*.15],fill=255)
            elif t==1: d.pieslice([hx-q,hy-q*1.0,hx+q,hy+q*1.0],0,180,fill=255); d.polygon([(hx-q,hy+2),(hx-q*.75,hy-q*.8),(hx-q*.3,hy-q*.25),(hx,hy-q*.95),(hx+q*.35,hy-q*.25),(hx+q*.8,hy-q*.75),(hx+q,hy+2)],fill=255)
            elif t==2:
                for a in np.linspace(-1.25,1.25,9)-PI/2: ex,ey=hx+np.cos(a)*q*1.5,hy+np.sin(a)*q*1.1; d.line([(hx,hy+q*.4),(ex,ey)],fill=255,width=int(max(2,q*.09))); [d.ellipse([ex+u*q*.2-q*.13,ey+v*q*.12-q*.13,ex+u*q*.2+q*.13,ey+v*q*.12+q*.13],fill=255) for u,v in((0,0),(-1,.4),(1,.4),(0,-1))]
            else:
                for u in np.linspace(0,1,9): p=np.array([tx+r.normal(0,1),y-l+u*q*2.4/S])*S; w=q*(.16+.26*np.sin(PI*(u*.8+.15))); d.ellipse([p[0]-w,p[1]-w,p[0]+w,p[1]+w],fill=255)
        cam.append(np.asarray(im.resize((N,N),Image.LANCZOS))/255.)
    sol=np.hypot(X-620,Y-215); ceu=np.clip(.2+.1*fbm(s=2)-.2*np.exp(-(sol/170)**2),0,1)*(sol>74); ceu=G(ceu,1.6)
    ton=[.2,.36,.6,.93]; bl=[2.2,1.,.4,0]; out=[]; T=lapis(ceu,np.zeros((N,N)),.75); out.append(compor([(T,GRAF)]))
    for k in range(4):
        m=G(cam[k],bl[k]) if bl[k] else cam[k]; nev=1-.45*np.clip((Y-[520,600,700,2000][k])/140,0,1)*(k<3); t=ton[k]*nev; T=T*(1-m)+m*np.clip(t*(1+[.03,.06,.12,.12][k]*GRAO),0,1); out.append(compor([(T,GRAF)]))
    grava('nevoa',out)
def papoula():
    c=Cena(262,480,390); ramo(c,[(0,-.1,-.4),(.1,-.9,-.3),(-.12,-2,-.3)],.028); ramo(c,[(-.1,-1.8,-.3),(-.65,-.9,-.3),(-1.0,-.1,-.25),(-1.18,-.02,-.2),(-1.22,-.2,-.2)],.022); c.add(esfera((-1.22,-.36,-.2),.16,24,30,(.8,1.25,.8)),tom=.12)
    f_papoula(c,rx(-.72)@ry(.12)); c.render(); mi=(c.T>.72)&(np.hypot(X-480,Y-380)<120)
    r=R(1); pel=[]
    for q in [curva([(480,416),(506,626),(449,914)],90),curva([(454,862),(310,626),(218,416),(171,395),(160,442)],90)]:
        for i in range(6,88,2): p=q[i]; s=r.choice([-1,1]); pel.append((np.array([p,p+np.array([s*13,-6+r.normal(0,3)])]),1.1))
    PE=linhas(pel,1.1,.6,.2); cons=[circ(480,375,275,215),circ(480,382,45,34),curva([(480,416),(506,626),(449,900)]),curva([(454,862),(310,626),(218,416),(171,395),(160,442)]),circ(160,484,36,54)]
    etapas('papoula',c,cons,liso=(.35,.95,.7),extra=lambda k:[(PE*(k>3),GRAF)])
def girassol():
    c=Cena(290,450,400); ramo(c,[(0,-.3,-.7),(.08,-1.2,-.6),(-.02,-2.,-.6)],.06); fo(c,(.05,-1.35,-.5),.5,1.0,1,larg=.45); fo(c,(.0,-1.55,-.5),2.7,.9,2,larg=.45); f_girassol(c,rx(-.38)@ry(-.2)); c.render()
    m2=G((np.hypot((X-435),(Y-385)*1.05)<166).astype(float),2); m2=np.maximum(m2,(Y>740)|((c.V!=0)&(np.isin(c.GR,[0,1,2]))))
    cons=[circ(442,392,360,340),circ(437,385,165,155),curva([(455,560),(475,740),(445,890)])]+[np.array([(437+165*np.cos(a),385+155*np.sin(a)),(442+355*np.cos(a),392+335*np.sin(a))]) for a in np.linspace(0,2*PI,22)[:-1]]
    etapas('girassol',c,cons,cor=SANG,cor2=SEPIA,masc2=m2.astype(float),liso=(0,0,0),L=26)
def gota():
    c=Cena(430,110,800); c.add(petala(2.05,.62,1.35,.3,.3,ponta=.45,cheia=.8,base=.06,onda=.03,nerv=.006,seed=3,r0=0,nu=130,nv=70),rz(.82)); c.render(ao=0,sombra=0); u_=G(np.where(c.m_,c.U,0),3); T=np.clip((.2+.32*(1-c.U)**1.6+.13*np.abs(c.V)**2.5+.05*np.sin(c.V*24))*c.m_,0,1); th=c.th
    def g(cx,cy,a,b,k,T):
        x,y=(X-cx)/a,(Y-cy)/b; d=np.hypot(x,y); m=d<1; sx,sy=(X-cx-a*.36)/(a*1.12),(Y-cy-b*.44)/(b*1.12); som=np.clip(1-np.hypot(sx,sy),0,1)**.4*1.15; caus=np.exp(-(((X-cx-a*.62)/(a*.33))**2+((Y-cy-b*.68)/(b*.28))**2))*.5
        if k>=2: T=np.where(m,T,np.clip(np.maximum(T,som)-caus*(d<1.45),0,1))
        if k>=3: s=(x*.62+y*.78); T=np.where(m,np.clip(.62-.62*np.clip(s*.5+.5,0,1)**1.1+.2*(d>.93),0,1),T)
        if k>=4: T=T*(1-np.clip(1.25-np.hypot((x+.38)/.2,(y+.42)/.13),0,1)); T=T*(1-np.clip(1.2-np.hypot((x+.1)/.05,(y+.6)/.05),0,1))
        return T,d
    GS=[(440,440,112,96),(275,610,48,41),(575,515,32,28),(560,270,34,29)]; out=[]; 
    for k in range(1,5):
        t=T.copy(); an=np.zeros((N,N))
        for q in GS: t,d=g(*q,k,t); an=np.maximum(an,np.exp(-((d-1)*q[2]/1.5)**2)*.6)
        q=lapis(t,th,.55 if k>1 else .2); out.append(compor([(q,GRAF),(c.contorno(.6),GRAF),(an*(.7 if k<3 else .5),GRAF)]))
    cons=compor([(linhas([circ(*q[:4]) for q in GS],1.8,.5,cons=True),GRAF),(c.contorno(.45),GRAF)]); grava('gota',[cons]+out)
def copo():
    c=Cena(235,440,440); nu,nv=120,120; u=np.linspace(0,1,nu)[:,None]; f=np.linspace(0,2.13*PI,nv)[None]; ab=u**2.6
    r=.1+.13*u+.52*ab*(1+.12*np.cos(f)); y=-1.25+1.75*u-.3*ab*np.cos(f)+.62*ab*np.maximum(-np.cos(f),0)**2.2; rr=r*(1+.03*f); xx=rr*np.sin(f)*1.05; zz=rr*np.cos(f)*.8; ex=ab*.1*np.cos(f); zz=zz-ex
    S=np.stack([xx*np.ones_like(u),y*np.ones_like(f),zz],-1); M=rx(.5)@rz(-.12); c.add(S,M); c.add(girar(tubo([(0,-.6,0),(.02,.1,0),(.05,.62,.0)],[.05,.062,.03],16,50),M),tom=.32)
    ramo(c,[(-.16,-1.05,-.62),(-.12,-1.5,-.6),(.05,-2.0,-.6)],[.095,.085,.08],.22); c.render(luz=(-.7,.5,.55),difusa=.55,ao=.4); 
    m=c.m_.astype(float); fundo=np.clip(.8+.14*fbm(s=3)-.25*np.exp(-(np.hypot(X-250,Y-250)/260)**2),0,1); b=G((np.minimum(np.minimum(X,N-X),np.minimum(Y,N-Y))+36*fbm(s=9)>42).astype(float),3); fundo*=b
    ct=c.contorno(.7); C=linhas([circ(440,300,190,130),curva([(260,320),(350,520),(400,720)]),curva([(620,320),(520,520),(450,720)]),curva([(415,720),(430,850),(450,900)])],1.8,.5,cons=True); th=c.th
    q1=lapis(fundo*(1-m)*.75,np.full((N,N),-.8),0,3,24); q2=fundo*(1-m)*(1+.05*GRAO); T=c.T
    grava('copo-de-leite',[compor([(C,CARV)]),compor([(ct,CARV)]),compor([(ct,CARV),(q1,CARV)]),compor([(ct*.8,CARV),(q2,CARV),(lapis(np.minimum(T,.4),th,.85),CARV)]),compor([(ct*.6,CARV),(q2*1.08,CARV),(lapis(np.clip(T*1.15-.08,0,1),th,.8),CARV)])])
def agua(r,y0,y1,n=40,cx=450,w=420):
    o=[]
    for i in range(n):
        y=y0+(y1-y0)*((i+r.random())/n); l=r.uniform(40,170)*(.5+(y-y0)/(y1-y0)); x=cx+r.uniform(-w,w); t=np.linspace(0,1,24); o.append((np.stack([x+(t-.5)*l*2,y+3*np.sin(t*9+i)],1),r.uniform(1.2,2.6)))
    return o
def lotus():
    c=Cena(330,450,560); f_lotus(c,rx(-1.12)); c.render(); r=R(2); W=linhas(agua(r,700,850,34),1.6,.5)*(1-c.m_)
    cons=[circ(450,440,390,250),circ(450,420,150,235),np.array([(450,130),(450,720)]),circ(450,650,330,70)]
    etapas('lotus',c,cons,liso=(0,.45,.25),extra=lambda k:[(W*(k>3),GRAF)])
def hibisco():
    c=Cena(285,450,410); ramo(c,[(0,-.1,-.9),(-.15,-.8,-.9),(-.5,-1.7,-.9)],.045); fo(c,(-.08,-.6,-.9),-.45,1.25,3,larg=.36,ab=1.45); fo(c,(-.12,-.75,-.9),-2.75,1.15,4,larg=.36,ab=1.45); fo(c,(.25,.25,-.9),.62,1.25,5,larg=.36,ab=1.45); f_hibisco(c,rx(-.4)@ry(.3)); c.render()
    m2=np.isin(c.GR,[0,1,2]).astype(float); cons=[circ(455,415,330,300)]+[circ(455+165*np.cos(a),415+150*np.sin(a),150,125,rot=a) for a in np.arange(5)*2*PI/5-.35]+[curva([(445,420),(560,380),(640,370)])]
    etapas('hibisco',c,cons,cor=SANG,cor2=SEPIA,masc2=m2,liso=(0,.35,.15))
def ninfeia():
    c=Cena(270,450,370); r=R(4)
    def pad(x,y,k,a0): 
        rr=np.linspace(0,1,40)[:,None]; f=np.linspace(a0+.22,a0+2*PI-.22,120)[None]; c.add(np.stack([x+rr*np.cos(f)*k,y+rr*np.sin(f)*k*.3,np.full((40,120),-.9)-rr*0+rr*np.sin(f)*.0-y*.3],-1),tom=.12,uvtom=lambda u,v:.1*(np.abs(np.sin(v*22))**6)+.12*u)
    for x,y,k,a in [(-1.0,-.28,.62,1.),(1.02,-.2,.66,2.),(.15,-.62,.72,4.4),(-1.25,.42,.4,0),(1.2,.5,.42,3),(-.3,.62,.3,2)]: pad(x,y,k,a)
    f_lotus(c,rx(-.98),(0,-.12,.2),.78,ab=.05); c.render(ao=.5); T=c.T; m=c.m_
    fl=T.copy(); y0=430; src=(2*y0+95-Y+7*np.sin(Y*.35+X*.01)*np.clip((Y-y0)/200,0,1)); xs=X+9*np.sin(Y*.23)*np.clip((Y-y0)/150,0,1); flor=np.where(c.GR>=6,1,0).astype(float); rf=map_coordinates(flor*(.35+.5*T),[np.clip(src,0,N-1),np.clip(xs,0,N-1)],order=1)*(Y>y0)
    ag=np.clip(.3+.28*(fbm(s=2)-.3)+.12*np.sin(Y*.16+4*fbm(s=3)),.06,.8); ag=np.where(rf>.05,ag*.45+rf*.25,ag+.15*(Y>520))*(1-m); b=G((np.minimum(np.minimum(X,N-X),np.minimum(Y,N-Y))+36*fbm(s=9)>45).astype(float),3); ag*=b; z=np.zeros((N,N)); sm=np.clip(G(m.astype(float),9)-m,0,1)*.5*np.roll(np.ones((N,N)),0)
    ct=c.contorno(.7); C=linhas([circ(450,365,235,150)]+[circ(450+x*270,370-y*270,k*270,k*81) for x,y,k in [(-1.0,-.28,.62),(1.02,-.2,.66),(.15,-.62,.72),(-1.25,.42,.4),(1.2,.5,.42),(-.3,.62,.3)]],1.7,.45,cons=True)
    grava('ninfeia',[compor([(C,GRAF)]),compor([(ct,GRAF)]),compor([(ct,GRAF),(lapis(np.minimum(T,.3),c.th,.1),GRAF),(lapis(ag*.5,z,.0,3,26),GRAF)]),compor([(ct,GRAF),(lapis(np.minimum(T,.55),c.th,.35),GRAF),(lapis(ag,z,.55,3,26),GRAF)]),compor([(ct,GRAF),(lapis(np.clip(T*1.1,0,1),c.th,.2),GRAF),(lapis(np.clip(ag*1.45+sm*b*(1-m),0,1),z,.45,3,26),GRAF)])])
def vaso():
    def pad(u,v):
        a=(v+1)*PI*0+v; t=np.zeros_like(u); A=(v*7)%1; k=lambda lo,hi:(u>lo)&(u<hi)
        lin=np.zeros_like(u)
        for q in(.12,.2,.42,.46,.70,.74,.93): lin=np.maximum(lin,(np.abs(u-q)<.007))
        f=(u-.46)/.24; g=(v*6)%1; mea=k(.47,.69)&(((np.abs(f-.12)<.075)&(g<.8))|((np.abs(g-.8)<.055)&(f>.05)&(f<.9))|((np.abs(f-.85)<.075)&(g>.25)&(g<.84))|((np.abs(g-.28)<.055)&(f>.36)&(f<.9))|((np.abs(f-.4)<.07)&(g>.24)&(g<.6)))
        h=(u-.2)/.22; tri=k(.21,.41)&(np.abs(((v*9)%1)-.5)*2<1-h)&~((np.abs(((v*9)%1)-.5)*2<.55-h)&(h>.12)); los=k(.75,.92)&((np.abs(((v*11)%1)-.5)*2+np.abs((u-.835)/.085)<.95)&~(np.abs(((v*11)%1)-.5)*2+np.abs((u-.835)/.085)<.45)); z=k(.12,.2)&(np.abs(((v*20+u*60)%1)-.5)<.2)
        return .62*np.maximum.reduce([lin*1.,mea*1.,tri*1.,los*1.,z*1.])
    c=Cena(300,450,520); pf=[(.42,-1.12),(.62,-1.0),(.98,-.45),(1.0,.05),(.72,.5),(.42,.72),(.4,.86),(.56,1.02)]; V=revolucao(pf); M=rx(.22); PP={}
    c.add(V,M,uvtom=pad); c.render(difusa=.75,ao=.12,sombra=0); Tp=c.T.copy(); c2=Cena(300,450,520); c2.add(V,M); c2.render(difusa=.75,ao=.12,sombra=0); T=c2.T; P=np.clip((Tp-T)/.5,0,1); yy=c.V*0
    boca=np.hypot((X-450)/(.52*300),(Y-(520-1.0*300*np.cos(.22)))/(.52*300*.235)); T=np.where(boca<.93,.85,T); P=np.where(boca<1,0,P)
    ch=np.clip(1-np.hypot((X-560)/390,(Y-843)/42),0,1)**.8*.7*(1-c.m_); th=np.full((N,N),0.)+(X-450)/330*.9; ct=c2.contorno(.7); el=[circ(450,520-y*300*np.cos(.22)+0*r,r*300,r*300*.22) for r,y in [(.42,-1.1),(1.0,-.2),(.72,.5),(.4,.86),(.56,1.02)]]
    C=linhas([np.array([(450,170),(450,880)])]+el+[curva([(450+s*x*300,520-y*300*np.cos(.22)) for x,y in pf]) for s in(1,-1)],1.7,.45,cons=True); Pl=np.clip(G((np.hypot(*np.gradient(G(P,.8)))>.12).astype(float),.7)*1.2,0,1)
    grava('vaso',[compor([(C,SANG)]),compor([(ct,SEPIA),(Pl*.55,SEPIA)]),compor([(ct,SEPIA),(Pl*.5,SEPIA),(lapis(np.minimum(T+.12*c.m_,.5),th,.1),SANG)]),compor([(ct,SEPIA),(lapis(np.clip(T+.16*c.m_,0,1),th,.4),SANG),(lapis(P*.62,th,.1,4),SEPIA)]),compor([(ct,SEPIA),(lapis(np.clip(T*1.15+.16*c.m_,0,1),th,.4),SANG),(lapis(P*.88,th,.1,4),SEPIA),(lapis(ch,np.zeros((N,N)),.7),SEPIA)])])
def rosa():
    c=Cena(268,450,390); ramo(c,[(0,-.2,-.6),(.06,-1.,-.5),(-.08,-2,-.5)],.05,.3); fo(c,(.05,-1.0,-.45),.05,1.1,1,larg=.4); fo(c,(.0,-1.2,-.45),PI-.05,1.1,2,larg=.4); fo(c,(-.02,-1.45,-.45),-.45,.7,3,larg=.4); f_rosa(c,rx(-.78),(0,.12,0),1.08); c.render()
    e=[]; t=np.linspace(0,5.2*PI,160); esp=np.stack([450+(16+t*7.2)*np.cos(t),300+(12+t*5.4)*np.sin(t)],1)
    cons=[circ(450,355,310,250),(esp+[0,45],2),circ(450,345,135,100),curva([(450,570),(470,700),(430,900)])]
    etapas('rosa',c,cons,liso=(0,.35,.2))
def escuro(id,c,cons,cor=CARV):
    m=c.m_.astype(float); b=G((np.minimum(np.minimum(X,N-X),np.minimum(Y,N-Y))+36*fbm(s=9)>42).astype(float),3); f=np.clip(.9+.1*fbm(s=3)-.14*np.exp(-(np.hypot(X-200,Y-160)/300)**2),0,1)*b*(1-m); ct=c.contorno(.65); th=c.th; T=c.T
    grava(id,[compor([(linhas(cons,1.7,.45,cons=True),cor)]),compor([(ct,cor)]),compor([(ct,cor),(lapis(f*.72,np.full((N,N),-.8),0,3,26),cor)]),compor([(ct*.8,cor),(f*(1+.04*GRAO),cor),(lapis(np.minimum(T,.45),th,.6),cor)]),compor([(ct*.6,cor),(f*1.05,cor),(lapis(np.clip(T*1.22-.09,0,1),th,.5),cor)])])
def lirio():
    c=Cena(290,460,440); ramo(c,[(-.1,-.2,-.5),(-.2,-.9,-.6),(-.05,-1.9,-.6)],.05,.35); fo(c,(-.18,-1.1,-.6),.35,1.2,1,larg=.2,tom=.3); fo(c,(-.15,-1.3,-.6),2.7,1.1,2,larg=.2,tom=.3); f_lirio(c,rx(-.62)@ry(.38)); c.render(luz=(-.75,.55,.45))
    escuro('lirio',c,[circ(470,415,350,330),np.array([(130,415),(820,415)])]+[np.array([(465,425),(465+345*np.cos(a),425+325*np.sin(a))]) for a in np.arange(6)*PI/3+.2]+[curva([(430,560),(405,720),(440,900)])])
def iris():
    c=Cena(285,450,400); ramo(c,[(0,-.05,-.1),(.05,-.9,-.3),(-.05,-2,-.3)],.05,.25); c.add(folha(1.7,.13,.25,.25,seed=1,r0=0),rx(-1.45)@rz(.1),(.05,-1.95,-.2),1,tom=.2); c.add(folha(1.6,.12,.3,.3,seed=2,r0=0),rx(-1.45)@rz(3),(-.1,-1.95,-.2),1,tom=.2); f_iris(c,rx(-1.12)); c.render()
    cons=[circ(450,260,165,215),circ(265,510,175,120,rot=.5),circ(635,510,175,120,rot=-.5),circ(450,600,120,165),curva([(450,480),(465,700),(440,900)])]
    etapas('iris',c,cons,liso=(0,.3,.15))
def peonia():
    c=Cena(245,450,400); ramo(c,[(0,-.3,-.7),(.04,-1.1,-.6),(-.06,-2,-.6)],.055,.3)
    for t,a,k,s in [((.1,-.95,-.6),-.25,1.2,1),((-.1,-1.0,-.6),PI+.3,1.2,2),((.05,-1.2,-.55),-.9,.95,3),((-.05,-1.25,-.55),PI+.95,.95,4)]: fo(c,t,a,k,s,larg=.3)
    f_peonia(c,rx(-.7),(0,-.05,0),1.02); c.render(ao=.6); cons=[circ(450,400,300,245),circ(450,370,165,135),circ(450,360,75,60),curva([(450,620),(465,780),(430,900)])]
    etapas('peonia',c,cons,cor=SEPIA,liso=(0,.45,.25))
def buque():
    c=Cena(215,450,470); pf=[(.36,-1.9),(.5,-1.82),(.72,-1.35),(.62,-.9),(.36,-.62),(.42,-.45)]; c.add(revolucao(pf),rx(.18),tom=.1); r=R(6)
    for i in range(15): a=i*2*PI/15+.1; fo(c,(.35*np.cos(a),.35*np.sin(a)+.35,-.9),a,1.35 if np.sin(a)>-.3 else .95,i,larg=.32,tom=.3)
    f_peonia(c,rx(-.55)@ry(-.1),(-.08,.2,.3),.72,2,46); f_rosa(c,rx(-.35)@ry(.5),(.85,.0,.05),.56,3,24); f_lirio(c,rx(-.75)@ry(-.5),(-.82,.72,.0),.72,4); f_iris(c,rx(-1.05)@ry(.1),(.12,1.32,-.35),.56,5); f_tulipa(c,rx(-1.1)@ry(.5),(.92,.88,-.2),.56,6)
    for x,y,k,a,b in [(-.92,-.12,.42,-.3,-.5),(.42,.78,.34,-.6,.2),(-.42,-.42,.34,.3,-.2),(.38,-.5,.36,.4,.3),(-.36,1.18,.32,-.8,-.2)]: f_margarida(c,rx(a)@ry(b),(x,y,.45),k,int(x*50)+60,14)
    c.render(ao=.6); ch=np.clip(1-np.hypot((X-540)/300,(Y-868)/26),0,1)**.8*.8*(1-c.m_); P=lambda x,y:(450+x*215,470-y*215)
    cons=[circ(450,360,400,330),circ(*P(-.08,.2),160,145),circ(*P(.85,0),125),circ(*P(-.82,.72),150),circ(*P(.12,1.32),115),circ(*P(.92,.88),85)]+[circ(*P(x,y),k*220) for x,y,k in [(-.92,-.12,.42),(.42,.78,.34),(-.42,-.42,.34),(.38,-.5,.36),(-.36,1.18,.32)]]+[curva([(450+s*x*215,470-y*215) for x,y in pf]) for s in(1,-1)]
    etapas('buque',c,cons,liso=(0,.3,.15),extra=lambda k:[(lapis(ch,np.zeros((N,N)),.6)*(k>4),GRAF)])
def mestre():
    from scipy.ndimage import sobel
    im=Image.open('scripts/fontes/belem.jpg').convert('L'); w,h=im.size; s=min(w,h); im=im.crop(((w-s)//2,(h-s)//2,(w+s)//2,(h+s)//2)).resize((N,N),Image.LANCZOS); a=np.asarray(im)/255.; bg=G(a,60); t=np.clip((bg-a)*2.6-.06,0,1); t2=G(t,1)
    g=[np.array([(k*N/6,8),(k*N/6,N-8)]) for k in range(1,6)]+[np.array([(8,k*N/6),(N-8,k*N/6)]) for k in range(1,6)]; GR=linhas(g,1.4,.4,.3)
    bl=np.clip(G(t,16)*1.6,0,.5); con=np.clip((G(t,1.2)-G(t,5))*3.2,0,1)
    grava('mestre',[compor([(GR,GRAF)]),compor([(GR,GRAF),(lapis(bl,None,.2),SANG)]),compor([(GR*.6,GRAF),(con*.7*(1+.2*GRAO),SANG)]),compor([(np.minimum(t2*1.2,.55)*(1+.15*GRAO),SANG),(con*.5,SANG)]),compor([(np.clip(t*1.35,0,1)*(1+.1*GRAO),SANG)])])
AULAS=dict(lavanda=lavanda,margarida=margarida,tulipa=tulipa,dente=dente,cerejeira=cerejeira,rosacea=rosacea,nevoa=nevoa,papoula=papoula,girassol=girassol,gota=gota,copo=copo,lotus=lotus,hibisco=hibisco,ninfeia=ninfeia,vaso=vaso,rosa=rosa,lirio=lirio,iris=iris,peonia=peonia,buque=buque,mestre=mestre)
if __name__=='__main__':
    for k in (sys.argv[1:] or AULAS): 
        try: AULAS[k]()
        except Exception as e:
            import traceback; print('ERRO',k); traceback.print_exc()
