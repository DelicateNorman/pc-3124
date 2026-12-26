"""Three independent evaluations of the sign in the ball stress comparison."""
import numpy as np
from numpy.polynomial.legendre import leggauss
from math import pi

def evaluate(n):
    t,w=leggauss(n)
    # Smooth compact bump in the southern strip.
    z=t/5-.5
    q=1-t*t
    chi=np.exp(-1/q)
    D=-10*t/q**2
    cp=chi*D
    cpp=chi*(D*D-50/q**2-200*t*t/q**3)
    Y=pi*((1-z*z)*cp-2*z*chi)
    Yz=pi*((1-z*z)*cpp-4*z*cp-2*chi)
    # Closed primitive on the ball, ignoring an additive constant.
    def field(r):
        R=np.sqrt(1-2*r*z+r*r)
        s=1-r*z+R
        g=-r*r/6-(2/R+np.log(2/s))/3
        gr=-r/3+(2*(r-z)/R**3+(-z+(r-z)/R)/s)/3
        gz=-(2*r/R**3+(r+r/R)/s)/3
        return g,gr,gz
    # A C-infinity radial cutoff that rises from zero to one.
    def cutoff(u):
        A=np.exp(-1/u);B=np.exp(-1/(1-u))
        return A/(A+B),A*B/(A+B)**2*(1/u**2+1/(1-u)**2)
    body=0.
    for a,b in [(.5,.75),(.75,1.)]:
        rr=(a+b)/2+t*(b-a)/2
        for r,wr in zip(rr,w):
            if r>.75:xi,dx=1.,0.
            else:
                xi,dx=cutoff(4*r-2)
                dx*=4
            g,gr,gz=field(r)
            angular=(1-z*z)*gz*gz/r**2
            volume=(gr*gr+angular-2*g)*(dx+2*xi/r)*Y
            contraction=dx*gr*gr*Y+xi*angular*Y/r+xi*gr*(1-z*z)*Yz*gz/r**2
            body+=(b-a)/2*wr*r*r*(w@(volume-2*contraction))/5
    g,gr,gz=field(1.)
    assert max(abs(gr))<1e-12
    surface=(w@(Y*((1-z*z)*gz**2-2*g)))/5
    # Independently integrate the first and second z derivatives using
    # the Legendre generating kernel, avoiding the radial primitive.
    s=(1+t[:,None])/2
    H=1-2*s*z+s**2
    Z=2-2*z
    first=-(2/Z**1.5+w@(H**(-1.5))/2)/3
    second=-(6/Z**2.5+w@(3*s*H**(-2.5))/2)/3
    Jz=-2*z*first**2+2*(1-z*z)*first*second-2*first
    assert min(Jz)>0 and max(abs(first-gz))<1e-12
    parts=-pi*(w@(Jz*chi*(1-z*z)))/5
    return body,surface,parts

for n in [96,192,288]:
    body,surface,parts=evaluate(n)
    print(n,'volume %.12f boundary %.12f parts %.12f'%(body,surface,parts))
    assert parts<-.01
    if n>=192:
        assert abs(surface-parts)<2e-10 and abs(body-parts)<2e-9
        assert abs(surface+parts)>.02 and abs(2*body-surface)>.01
print('Opposite sign and doubled stress rejected.')
