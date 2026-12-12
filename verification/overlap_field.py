"""Full-width Kirchhoff--Love Galerkin verification. Length mm, stress MPa.

Periodic Fourier or periodic cubic spline in x; C1 Hermite elements in y.
No analytical strip response or discreteness coefficient enters the field solver.
"""
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.linalg import eigh, solve_banded

L, B, T, E, NU = 1000., 150., 1.5, 200000., .3
D = E*T**3/(12*(1-NU**2))
Q = 2*np.pi/L


def hermite(s, h, derivative):
    if derivative == 0:
        return np.array([1-3*s*s+2*s**3, h*(s-2*s*s+s**3),
                         3*s*s-2*s**3, h*(s**3-s*s)])
    if derivative == 1:
        return np.array([(-6*s+6*s*s)/h, 1-4*s+3*s*s,
                         (6*s-6*s*s)/h, 3*s*s-2*s])
    return np.array([(-6+12*s)/h**2, (-4+6*s)/h, (6-12*s)/h**2, (6*s-2)/h])


def cubic(t, order):
    if order == 0:
        return np.array([(1-t)**3, 4-6*t*t+3*t**3, 1+3*t+3*t*t-3*t**3, t**3])/6
    if order == 1:
        return np.array([-3*(1-t)**2, -12*t+9*t*t, 3+6*t-9*t*t, 3*t*t])/6
    return np.array([6*(1-t), -12+18*t, 6-18*t, 6*t])/6


class Axis:
    def __init__(self, modes, spline):
        self.m = np.arange(modes+1)
        self.n = 2*modes if spline else 2*modes+1
        self.spline = spline
        self.weights = np.r_[1., np.full(modes, 2.)]
        if spline:
            self.weights[-1] = 1.
            nodes, weights = leggauss(4)
            self.symbol = np.array([sum(w/2*abs(self.basis(np.array([(s+1)*L/(2*self.n)]),j)[:,0])**2
                                        for s,w in zip(nodes, weights)) for j in range(3)])
        else:
            self.symbol = np.array([np.ones_like(self.m), (Q*self.m)**2, (Q*self.m)**4])
        self.symbol[1:,0] = 0.

    def basis(self, x, derivative=0):
        x = np.atleast_1d(x)
        if not self.spline:
            return (1j*Q*self.m[:,None])**derivative*np.exp(1j*Q*self.m[:,None]*x)
        u = x*self.n/L
        cell = np.floor(u).astype(int)
        # Evaluate the cubic in exp(i*k*h)-1. In derivative symbols
        # the constant (and for curvature, linear) terms vanish exactly.
        t=u-cell
        sh=cubic(t,derivative)
        z=np.expm1(2j*np.pi*self.m[:,None]/self.n)
        c0=1. if derivative==0 else 0.
        c1=(1+t,1.,0.)[derivative]
        poly=c0+z*(c1+z*(sh[2]+3*sh[3]+z*sh[3]))
        return np.exp(2j*np.pi*self.m[:,None]*(cell-1)/self.n)*poly*(self.n/L)**derivative



class Sheet:
    def __init__(self, overlap, eps, h, extra=()):
        self.o, self.e = overlap, eps
        self.ports = np.unique([0., eps, overlap-eps, overlap, *extra])
        if not np.allclose(self.ports+self.ports[::-1],overlap):
            raise ValueError("Use reflection-paired transverse stations")
        cuts = np.r_[self.ports, B]
        self.y = np.r_[0., np.concatenate([np.linspace(a,b,int(np.ceil((b-a)/h))+1)[1:]
                                          for a,b in zip(cuts[:-1],cuts[1:])])]
        ne = len(self.y)-1
        self.nd = 2*ne+2
        self.ids = 2*np.arange(ne)[:,None]+np.arange(4)
        self.h = np.diff(self.y)
        self.terms = np.zeros((4,7,self.nd))
        self.local = np.zeros((4,ne,4,4))
        for z,w in zip(*leggauss(4)):
            shapes = [np.array([hermite((z+1)/2,h,j) for h in self.h]) for j in range(3)]
            v, g, k = shapes
            for n,(a,b) in enumerate([(v,v),(g,g),(k,k),(v,k)]):
                block = (w*self.h/2)[:,None,None]*a[:,:,None]*b[:,None,:]
                if n == 3:
                    block = block + block.transpose(0,2,1)
                self.local[n] += block
        for i in range(4):
            for j in range(4):
                self.terms[:,3+i-j,self.ids[:,j]] += self.local[:,:,i,j]
        self.portids = 2*np.searchsorted(self.y,self.ports)
        self.loads = np.eye(self.nd)[:,self.portids]

    def forms(self, sym):
        v,g,k,c = self.terms
        return D*(sym[0]*k+sym[2]*v+sym[1]*(2*(1-NU)*g-NU*c)), T*sym[1]*v

    def spectrum(self, sym):
        # Integrated element-curvature coordinates. The physical span is
        # identical to nodal Hermite FE, but the affine mode is represented
        # without subtracting nearly equal curvatures in the stiffness.
        key=tuple(sym)
        if not hasattr(self,'modal_cache'): self.modal_cache={}
        if key in self.modal_cache: return self.modal_cache[key]
        v=np.eye(self.nd)[0]; g=np.eye(self.nd)[1]/B
        mapping=[v,g]
        quad=[[],[],[]]
        for i,h in enumerate(self.h):
            c0=np.zeros(self.nd); c1=c0.copy()
            c0[2+2*i]=c1[3+2*i]=1/(B**2*np.sqrt(h/B))
            for z,w in zip(*leggauss(4)):
                s=(z+1)/2
                shape=v+h*s*g+h*h*((s*s/2-s**3/6)*c0+s**3*c1/6)
                slope=g+h*((s-s*s/2)*c0+s*s*c1/2)
                for arr,val in zip(quad,(shape,slope,(1-s)*c0+s*c1)):
                    arr.append(val*np.sqrt(h*w/2))
            v=v+h*g+h*h*(c0/3+c1/6)
            g=g+h*(c0+c1)/2
            mapping.extend([v,g])
        v,g,k=map(np.array,quad)
        mass=v.T@v
        cross=k.T@v
        elastic=D*(sym[0]*(k.T@k)+sym[2]*mass+sym[1]*(2*(1-NU)*(g.T@g)-NU*(cross+cross.T)))
        tau,vec=eigh(T*sym[1]*mass,elastic)
        vec=np.array(mapping)@vec
        if vec[0,-1]<0: vec[:,-1]*=-1
        self.modal_cache[key]=tau,vec
        return tau,vec

    def free(self, sym):
        tau,vec=self.spectrum(sym)
        return 1/tau[-1],vec[:,-1]/np.sqrt(tau[-1]),1/tau[-2]

    def response(self, sym, stress, harmonic, free):
        k,g = self.forms(sym)
        if harmonic==0:
            # Unit nodal force on an affine-gauged beam: piecewise cubic,
            # exactly in this Hermite space at every source station.
            y,z=self.y[:,None],self.ports[None,:]
            a,b=np.minimum(y,z),np.maximum(y,z)
            sol=np.empty_like(self.loads)
            sol[::2]=a*a*(3*b-a)/(6*D)
            sol[1::2]=np.where(y<z,y*(2*z-y),z*z)/(2*D)
            return sol
        if harmonic==1:
            tau,vec=self.spectrum(sym)
            sig,u,_=free
            stable=(vec[:,:-1]/(1-stress*tau[:-1]))@vec[self.portids,:-1].T
            return stable+u[:,None]*u[self.portids]/(sig-stress)
        return solve_banded((3,3),k-stress*g,self.loads)

    def traces(self, y, derivative=0):
        i=np.clip(np.searchsorted(self.y,y,side='right')-1,0,len(self.h)-1)
        sh=hermite((y-self.y[i])/self.h[i],self.h[i],derivative)
        out=np.zeros(self.nd)
        out[self.ids[i]]=sh
        return out


class Field:
    def __init__(self, sheet, axis, d):
        self.sheet,self.ax,self.d=sheet,axis,d
        self.free=sheet.free(axis.symbol[:,1])
        self.stress=self.free[0]+d
        self.sol=np.array([sheet.response(sym,self.stress,m,self.free) for m,sym in enumerate(axis.symbol.T)])
        one=self.sol[:,sheet.portids,:]
        self.R=one+one[:,::-1,::-1]
        self.symdef=np.max(abs(self.R-self.R.transpose(0,2,1)))/np.max(abs(self.R))


def grid(n1,n2,offset=0.,kind='uniform'):
    x=[]; row=[]; w=[]
    for r,n in enumerate((n1,n2)):
        a=2*np.pi*np.arange(n)/n
        if kind=='cluster':
            a=a+.55*np.sin(a)
        p=np.ones(n) if kind!='weighted' else 1+.22*np.cos(2*a)
        x.extend((L*(a/(2*np.pi)+offset*r/n))%L)
        row.extend([r]*n); w.extend(p/p.sum())
    return np.array(x),np.array(row),np.array(w)
