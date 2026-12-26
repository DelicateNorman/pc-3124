"""Symbolic identities for the curvature construction and ball potential."""
from sympy import symbols, diff, Rational, sqrt, log, simplify, factor, integrate, cancel

z,r=symbols("z r",real=True)
h=(1-z)**5*(4725*z**4+29565*z**3+76075*z**2+98711*z+57180)/415800
def sphere(f):
    return diff((1-z*z)*diff(f,z),z)
def flatness(f):
    return all(diff(f,z,k).subs(z,1)==0 for k in range(5))
A=(1-z)**4
B=(1+z)**5
c=-integrate(z*A*B,(z,-1,1))/integrate(z*A,(z,-1,1))
assert c==Rational(4,231)
assert factor(sphere(h)+2*h-A*(B+c))==0 and flatness(h)
assert factor(sphere(h)+2*h-A*B)!=0
assert not flatness(h+(1-z)**4)
print('Curvature profile, vanishing order and moment balance verified. Two changes rejected.')

# The radial integral of the generating function has a direct logarithmic primitive.
D=sqrt(1-2*r*z+r*r)
L=log(2/(1-r*z+D))
assert simplify(diff(L,r)-(1/D-1)/r)==0
G=-r*r/6-(2/D+L)/3
# Axisymmetric Euclidean Laplacian. Reduce to rational functions of D.
def zero(expr):
    d=symbols("d",positive=True)
    if expr.has(r):
        expr=expr.subs(D,d).subs(z,(1+r*r-d*d)/(2*r))
    else:
        expr=expr.subs(D.subs(r,1),d).subs(z,1-d*d/2)
    return cancel(expr)==0
assert zero(diff(r*r*diff(G,r),r)+sphere(G)+r*r)
assert zero(diff(G,r).subs(r,1))
assert not zero(diff(G+r*r/3,r).subs(r,1))
print('Ball formula solves the Poisson equation, with zero flux off the pole. Reversing the quadratic term fails.')

s=symbols('s',positive=True)
D0=(1-s);D1=(1+s)
weight=(1-s*s)/s*(1/D0-1/D1)
assert simplify(weight-2)==0
assert simplify(-weight*2/3+Rational(4,3))==0
print('Flux of Poisson approximants equals -4 pi/3.')
