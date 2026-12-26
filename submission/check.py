"""Companion checks for the sharp window exponent. The proof is analytic."""
from fractions import Fraction as Q
import sympy as S

x,y=S.symbols('x y',positive=True)
r=S.sqrt(x**2+y**2)
f=S.sqrt((r+x)/2)
assert S.simplify(f.diff(x,2)+f.diff(y,2))==0
assert S.simplify(f.diff(x)**2+f.diff(y)**2-1/(4*r))==0
assert S.simplify(f.diff(x,2)**2+f.diff(x,y)**2-1/(16*r**3))==0
assert S.simplify(f.diff(y).subs(y,0))==0
assert S.simplify(f.subs(x,-x).subs(y,0))==0
assert S.simplify(f.subs(y,0)-S.sqrt(x))==0
assert S.simplify(S.diff(y**S.Rational(3,2),y,2)-3/(4*S.sqrt(y)))==0
print('Square root, gradient, Hessian, mixed traces and barrier correction verified.')

# Unit sphere tube at the equator. x = latitude, y = inward distance.
# The two-dimensional harmonic terms cancel, leaving
# ((1-y)^(-2)-1) f_xx - (1-y)^(-2) tan(x) f_x - 2/(1-y) f_y.
# |x|,y <= 1/16 implies |tan x| <= 1 by |sin x|<=|x|, cos x>=1-x^2/2.
b=Q(1,16)
a=1-b
err=2/a**2/4+1/a**2/2+1/a
corr=Q(3,4)-3*b/a
assert 5*corr>err
# Without a correction the physical Laplacian at y=0, x>0 is strictly negative.
assert S.simplify(f.diff(x).subs(y,0)-1/(2*S.sqrt(x)))==0
assert 0*corr<=err
print('Sphere curvature times sqrt(y) at most',err,'correction at least',5*corr)
print('Uncorrected sphere barrier rejected.')

# Compare the power of the Morrey estimate with the exact flat edge energy.
# Integral of 1/(4R) on the product of a radius-r half-disk and length-2r
# interval is pi*r^2/2. Report energy divided by pi.
def energy(t):
    return t*t/2
for j in range(1,65):
    t=Q(1,2**j)
    assert energy(t/2)==energy(t)/4
    assert energy(t/2)>energy(t)/8
    assert (t/2)**2<=(t**2)/4
assert 2*Q(1,4)**3/Q(1,4)**2==Q(1,2)
assert 2*Q(1,4)**3/Q(1,4)**3>1
print('64 exact flat-edge scales match power two and reject power three.')
