"""Buscador amplio de las pruebas 18 a 21 y fabricante de tablas de la 17. No se ejecuta solo.

A diferencia de buscador.py, cada signo puede valer una letra, una sílaba de dos o de tres letras, una palabra entera o nada (nulo). La nota es la probabilidad de que el castellano siga con cada trozo, según
las tres letras anteriores, menos lo que cuesta repartir un mismo valor entre varios signos. Ocho copias a distinta temperatura se pasan las soluciones buenas.
"""
import re
from collections import Counter

import numpy as np
from numba import njit, prange

import cifra_comun as cc

VOC, CON = "aeiou", "bcdfghjklmnpqrstvxyz"
GRU = ["bl", "br", "cl", "cr", "dr", "fl", "fr", "gl", "gr", "pl", "pr", "tr"]
TEMPERATURAS = np.array([3, 3.7, 4.5, 5.4, 6.4, 7.6, 9, 11])
PASOS = 2500
MANDOS = ["tres", "palabras", "variantes_letra", "variantes_silaba", "nulos"]


def frecuentes(pal):
    return [p for p, _ in sorted(Counter(p for p in pal if len(p) > 1).items(), key=lambda t: (-t[1], t[0]))]


def sortear_mandos(rng):
    """Una tabla cualquiera: con o sin sílabas de tres letras, cuántas palabras, cuántos signos por letra, qué parte de las sílabas tiene dos y cuántos nulos."""
    return [int(rng.integers(2)), int(rng.integers(0, 401)), int(rng.integers(1, 6)), round(float(rng.uniform(0, 0.6)), 3), round(float(rng.uniform(0, 0.1)), 4)]


def texto(rng, pal, frec, mandos, n=cc.N_A, error=cc.ERROR):
    """Un trozo del Quijote escrito con una tabla de esos mandos. Devuelve signos y valor verdadero de cada uno ('' si es nulo)."""
    tres, lista, vl, vs, nulos = mandos
    i, enteras = int(rng.integers(0, len(pal) - 6 * n)), set(frec[:int(lista)])
    patron = (r"[bcdfgpt][lr][aeiou]|[bcdfghjklmnpqrstvxyz][aeiou][nsr](?![aeiou])|" if tres else "") + r"[bcdfghjklmnpqrstvxyz][aeiou]|[a-z]"
    verdad, resto = [], ""
    for p in pal[i:i + 5 * n]:
        if p in enteras:
            verdad += re.findall(patron, resto) + ["=" + p]
            resto = ""
        else:
            resto += p
    verdad += re.findall(patron, resto)
    verdad = [u for v in verdad for u in (["*", v] if rng.random() < nulos else [v])][:n]
    base, m = {}, 0
    for u in sorted(set(verdad)):
        k = 4 if u == "*" else 1 if u[0] == "=" else int(rng.integers(1, vl + 1)) if len(u) == 1 else 1 + int(rng.random() < vs)
        base[u] = (m, k)
        m += k
    s = np.array([base[u][0] + int(rng.integers(base[u][1])) for u in verdad])
    mal = rng.random(n) < error
    s[mal] = rng.integers(0, m, mal.sum())
    return s, ["" if u == "*" else u.lstrip("=") for u in verdad]


def inventario(pal, ncvc=80, nword=200):
    txt="".join(pal[:120000])
    U=list("abcdefghijklmnopqrstuvxyz")+[c+v for c in CON for v in VOC]+[g+v for g in GRU for v in VOC]
    s=set(U)
    cvc=Counter(m for m in re.findall(r"(?=([bcdfghjklmnpqrstvxyz][aeiou][nsrl])(?![aeiou]))",txt))
    for u,_ in sorted(cvc.items(),key=lambda t:(-t[1],t[0]))[:ncvc]:
        if u not in s: U.append(u); s.add(u)
    w=Counter(p for p in pal if len(p)>1); n=0
    for u,_ in sorted(w.items(),key=lambda t:(-t[1],t[0])):
        if n>=nword: break
        n+=1
        if u not in s: U.append(u); s.add(u)
    return U+[""]
def modelo(pal,U,a=8.0,nulo=0.03,sigma=(0.45,0.85,0.8,0.6)):
    t="".join(pal); x=np.frombuffer(t.encode(),dtype=np.uint8).astype(np.int64)-97
    n=len(x); V=len(U); B=26
    ctx=[np.zeros(n,np.int64)]
    c1=np.r_[0,x[:-1]]; c2=np.r_[0,0,x[:-2]]; c3=np.r_[0,0,0,x[:-3]]
    K=[None,c1,c2*B+c1,c3*B*B+c2*B+c1]
    P=np.zeros((B**3,V),np.float32)
    N=[None]+[np.bincount(K[o],minlength=B**o).astype(np.float64) for o in (1,2,3)]
    p0=np.zeros(V)
    for u,s in enumerate(U):
        if s=="": P[:,u]=np.log(nulo); p0[u]=nulo; continue
        ok=np.ones(n,bool)
        for j,ch in enumerate(s):
            ok[:n-j]&=(x[j:]==ord(ch)-97); 
            if j: ok[n-j:]=False
        i=np.flatnonzero(ok); g=(len(i)+0.3)/n
        pr=np.full(1,g)
        q1=(np.bincount(K[1][i],minlength=B)+a*g)/(N[1]+a)
        q2=(np.bincount(K[2][i],minlength=B**2)+a*np.tile(q1,B))/(N[2]+a)
        q3=(np.bincount(K[3][i],minlength=B**3)+a*np.tile(q2,B))/(N[3]+a)
        sg=sigma[0] if len(s)==1 else sigma[1] if len(s)==2 else sigma[2] if s[:2] in GRU and len(s)==3 else sigma[3]
        P[:,u]=np.log(q3*sg); p0[u]=g*sg
    lon=np.array([min(3,len(s)) for s in U]); cod=np.array([sum((ord(c)-97)*B**k for k,c in enumerate(reversed(s[-3:]))) for s in U],dtype=np.int64)
    return P,p0/p0.sum(),lon,cod
POT=np.array([1,26,676,17576])
@njit(inline="always")
def contexto(x,val,i,lon,cod,POT):
    c=0; l=0; j=i-1
    while l<3 and j>=0:
        u=val[x[j]]; c+=(cod[u]*POT[l])%17576; l+=lon[u]; j-=1
        if l>=3: break
    return c%17576
@njit
def total(x,val,k,q,P,lon,cod,POT):
    f=0.0
    for i in range(len(x)): f+=P[contexto(x,val,i,lon,cod,POT),val[x[i]]]
    for u in range(len(k)):
        if k[u]>0: f-=q[u]*np.log(k[u])
    return f
@njit
def tramo(x,m,P,ac,ini,pos,val,k,q,marca,sello,T,pasos,lon,cod,POT,sab):
    n,V=len(x),len(k)
    lista=np.empty(n,np.int64)
    for _ in range(pasos):
        s=np.random.randint(m)
        if sab[s]>=0: continue
        a=val[s]; b=min(V-1,np.searchsorted(ac,np.random.random()))
        if a==b: continue
        r=ini[s+1]-ini[s]; d=0.0
        for u in (a,b):
            if k[u]>0: d+=q[u]*np.log(k[u])
        sello[0]+=1; nl=0
        for j in range(ini[s],ini[s+1]):
            for i in range(pos[j],min(n,pos[j]+5)):
                if marca[i]!=sello[0]:
                    marca[i]=sello[0]; lista[nl]=i; nl+=1
        for z in range(nl): d-=P[contexto(x,val,lista[z],lon,cod,POT),val[x[lista[z]]]]
        val[s]=b
        for z in range(nl): d+=P[contexto(x,val,lista[z],lon,cod,POT),val[x[lista[z]]]]
        k[a]-=1;k[b]+=1;q[a]-=r;q[b]+=r
        for u in (a,b):
            if k[u]>0: d-=q[u]*np.log(k[u])
        if not(d>=0 or np.random.random()<np.exp(d/T)):
            val[s]=a; k[a]+=1;k[b]-=1;q[a]+=r;q[b]-=r
@njit
def uno(x,m,P,p1,sem,Ts,rondas,pasos,lon,cod,POT,sab):
    np.random.seed(sem); n,V,R,ac=len(x),len(p1),len(Ts),np.cumsum(p1)
    c=np.zeros(m+1,np.int64)
    for i in x: c[i+1]+=1
    ini=np.cumsum(c); pos,w=np.empty(n,np.int64),ini.copy()
    for i in range(n): pos[w[x[i]]]=i; w[x[i]]+=1
    val=np.empty((R,m),np.int64);k=np.zeros((R,V),np.int64);q=np.zeros((R,V),np.int64);E=np.zeros(R)
    marca,sello=np.full(n,-1,np.int64),np.zeros(1,np.int64)
    for r in range(R):
        for s in range(m):
            v=sab[s] if sab[s]>=0 else min(V-1,np.searchsorted(ac,np.random.random())); val[r,s]=v;k[r,v]+=1;q[r,v]+=ini[s+1]-ini[s]
    mejor,mv=-1e18,val[0].copy()
    for _ in range(rondas):
        for r in range(R):
            tramo(x,m,P,ac,ini,pos,val[r],k[r],q[r],marca,sello,Ts[r],pasos,lon,cod,POT,sab)
            E[r]=total(x,val[r],k[r],q[r],P,lon,cod,POT)
            if E[r]>mejor: mejor=E[r]; mv[:]=val[r]
        for r in range(R-1):
            if np.log(np.random.random())<(E[r+1]-E[r])*(1/Ts[r]-1/Ts[r+1]):
                for arr in (val,k,q):
                    t=arr[r].copy();arr[r]=arr[r+1];arr[r+1]=t
                e=E[r];E[r]=E[r+1];E[r+1]=e
    k0,q0=np.zeros(V,np.int64),np.zeros(V,np.int64)
    for s in range(m): k0[mv[s]]+=1;q0[mv[s]]+=ini[s+1]-ini[s]
    for T in np.array([3.0,2.0,1.5,1.0,0.7,0.4]): tramo(x,m,P,ac,ini,pos,mv,k0,q0,marca,sello,T,60000,lon,cod,POT,sab)
    return total(x,mv,k0,q0,P,lon,cod,POT)/n,mv
@njit(parallel=True)
def varios(x,m,P,p1,sem,A,Ts,rondas,pasos,lon,cod,POT,sab):
    v,vals=np.empty(A),np.empty((A,m),np.int64)
    for a in prange(A): v[a],vals[a]=uno(x,m,P,p1,sem+a,Ts,rondas,pasos,lon,cod,POT,sab)
    return v,vals


def buscar(x, M, semilla, arranques=8, rondas=500, sabido=None):
    """M: lo que devuelve preparar(). sabido: valor ya conocido de cada signo, o -1. Devuelve notas y tablas de mejor a peor."""
    m = int(x.max()) + 1
    v, t = varios(x, m, M["P"], M["p1"], semilla, arranques, TEMPERATURAS, rondas, PASOS, M["lon"], M["cod"], POT, np.full(m, -1, np.int64) if sabido is None else sabido)
    o = np.argsort(-v, kind="stable")
    return v[o], t[o]


def preparar(pal):
    U = inventario(pal, nword=250)
    P, p1, lon, cod = modelo(pal, U)
    return {"U": U, "P": P, "p1": p1, "lon": lon, "cod": cod, "num": {u: i for i, u in enumerate(U)}}


def verdadera(x, verdad):
    """Valor verdadero de cada signo, como texto."""
    v = [[] for _ in range(int(x.max()) + 1)]
    for s, u in zip(x.tolist(), verdad):
        v[s].append(u)
    return [max(sorted(set(z)), key=z.count) for z in v]


def nota_de(x, valores, M):
    """Nota de una tabla dada como textos; lo que el buscador no puede representar cuenta como «e»."""
    t = np.array([M["num"].get(u, M["num"]["e"]) for u in valores])
    k, q = np.bincount(t, minlength=len(M["U"])), np.bincount(t[x], minlength=len(M["U"]))
    return total(x, t, k, q, M["P"], M["lon"], M["cod"], POT) / len(x)


def acierto(x, tabla, valores, M, sabido=None):
    """Parte del texto bien leída, sin contar nulos ni signos ya conocidos."""
    ig = np.array([M["U"][a] == b for a, b in zip(tabla, valores)])
    j = np.array([b != "" for b in valores]) & (True if sabido is None else sabido < 0)
    return float(ig[x][j[x]].mean())


def acuerdo(x, t, M):
    """Parte del texto que leen igual las dos mejores tablas."""
    return float(np.array([M["U"][a] == M["U"][b] for a, b in zip(t[0], t[1])])[x].mean())


def como_la_carta(root, semilla, cuantos, n=cc.N_A):
    """Textos de control con tablas sacadas de las 160 que la prueba 17 encontró más parecidas a la carta. Si aún no existen, tablas cualesquiera (solo para ensayar)."""
    import csv
    from pathlib import Path
    ruta, pal = Path(root) / "resultados" / "prueba_tablas_compatibles_aceptadas.csv", cc.palabras(root, 1)
    frec = frecuentes(pal)
    lista = [[float(v) for v in f] for f in list(csv.reader(open(ruta, encoding="utf-8")))[1:]] if ruta.exists() else None
    for i in range(cuantos):
        rng = np.random.default_rng([semilla, i])
        mandos = lista[int(rng.integers(len(lista)))] if lista else sortear_mandos(rng)
        mandos = [int(mandos[0]), int(mandos[1]), int(mandos[2]), mandos[3], mandos[4]]
        s, verdad = texto(rng, pal, frec, mandos, n)
        yield i, mandos, cc.a_enteros(s.tolist()), verdad, rng
