"""Buscador amplio de la tanda 32 a 36: el de buscador_amplio.py, con una pista por signo sobre su clase de valor. No se ejecuta solo.

La pista es blanda: suma puntos a las tablas que dan a cada signo una clase probable, sin prohibir las demás. Clases: las de buscador_clases.py (0 letra, 1 sílaba, 2 palabra, 3 nulo).
"""
import numpy as np
from numba import njit, prange

import buscador_amplio as ba
from buscador_amplio import contexto, total
from buscador_clases import clase


@njit
def extra(val,sab,tu):
    e=0.0
    for s in range(len(val)): e+=sab[s,tu[val[s]]]
    return e
@njit
def tramo(x,m,P,ac,ini,pos,val,k,q,marca,sello,T,pasos,lon,cod,POT,sab,tu):
    n,V=len(x),len(k)
    lista=np.empty(n,np.int64)
    for _ in range(pasos):
        s=np.random.randint(m)
        
        a=val[s]; b=min(V-1,np.searchsorted(ac,np.random.random()))
        if a==b: continue
        r=ini[s+1]-ini[s]; d=sab[s,tu[b]]-sab[s,tu[a]]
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
def uno(x,m,P,p1,sem,Ts,rondas,pasos,lon,cod,POT,sab,tu):
    np.random.seed(sem); n,V,R,ac=len(x),len(p1),len(Ts),np.cumsum(p1)
    c=np.zeros(m+1,np.int64)
    for i in x: c[i+1]+=1
    ini=np.cumsum(c); pos,w=np.empty(n,np.int64),ini.copy()
    for i in range(n): pos[w[x[i]]]=i; w[x[i]]+=1
    val=np.empty((R,m),np.int64);k=np.zeros((R,V),np.int64);q=np.zeros((R,V),np.int64);E=np.zeros(R)
    marca,sello=np.full(n,-1,np.int64),np.zeros(1,np.int64)
    for r in range(R):
        for s in range(m):
            v=min(V-1,np.searchsorted(ac,np.random.random()))
            val[r,s]=v;k[r,v]+=1;q[r,v]+=ini[s+1]-ini[s]
    mejor,mv=-1e18,val[0].copy()
    for _ in range(rondas):
        for r in range(R):
            tramo(x,m,P,ac,ini,pos,val[r],k[r],q[r],marca,sello,Ts[r],pasos,lon,cod,POT,sab,tu)
            E[r]=total(x,val[r],k[r],q[r],P,lon,cod,POT)+extra(val[r],sab,tu)
            if E[r]>mejor: mejor=E[r]; mv[:]=val[r]
        for r in range(R-1):
            if np.log(np.random.random())<(E[r+1]-E[r])*(1/Ts[r]-1/Ts[r+1]):
                for arr in (val,k,q):
                    t=arr[r].copy();arr[r]=arr[r+1];arr[r+1]=t
                e=E[r];E[r]=E[r+1];E[r+1]=e
    k0,q0=np.zeros(V,np.int64),np.zeros(V,np.int64)
    for s in range(m): k0[mv[s]]+=1;q0[mv[s]]+=ini[s+1]-ini[s]
    for T in np.array([3.0,2.0,1.5,1.0,0.7,0.4]): tramo(x,m,P,ac,ini,pos,mv,k0,q0,marca,sello,T,60000,lon,cod,POT,sab,tu)
    return (total(x,mv,k0,q0,P,lon,cod,POT)+extra(mv,sab,tu))/n,mv
@njit(parallel=True)
def varios(x,m,P,p1,sem,A,Ts,rondas,pasos,lon,cod,POT,sab,tu):
    v,vals=np.empty(A),np.empty((A,m),np.int64)
    for a in prange(A): v[a],vals[a]=uno(x,m,P,p1,sem+a,Ts,rondas,pasos,lon,cod,POT,sab,tu)
    return v,vals


def buscar(x, M, semilla, pistas, arranques=8, rondas=400):
    """pistas: una fila por signo y una columna por clase, en unidades de nota. La nota devuelta las incluye."""
    m = int(x.max()) + 1
    v, t = varios(x, m, M["P"], M["p1"], semilla, arranques, ba.TEMPERATURAS, rondas, ba.PASOS, M["lon"], M["cod"], ba.POT, np.asarray(pistas, float), np.array([clase(u) for u in M["U"]]))
    o = np.argsort(-v, kind="stable")
    return v[o], t[o]
