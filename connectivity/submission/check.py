"""Independent exact checks of the local algebra, not of the analytical theorem."""
from fractions import Fraction as F
from itertools import product


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def check_translation(h, a, p):
    # x -> x + h eta(x), grad eta = a, old gradient p.
    # Solve the transpose Jacobian equation by exact elimination.
    def pull(sign):
        q = [[(i == j) + sign*a[i]*h[j] for j in range(3)]+[p[i]]
             for i in range(3)]
        jac = F(1)
        for i in range(3):
            pivot = q[i][i]
            jac *= pivot
            q[i] = [x / pivot for x in q[i]]
            for j in range(3):
                if j != i:
                    q[j] = [x-q[j][i]*y for x, y in zip(q[j],q[i])]
        v = [q[i][-1] for i in range(3)]
        area = (1+sign*h[0]*a[0])*(1+sign*h[1]*a[1])-h[0]*a[1]*h[1]*a[0]
        assert area == jac and jac > 0
        return area, jac*dot(v,v)

    ar, en = pull(1)
    al, el = pull(-1)
    assert ar+al == 2
    exact = 2*dot(h,p)**2*dot(a,a)/(1-dot(h,a)**2)
    assert en+el-2*dot(p,p) == exact
    assert exact <= 3*dot(h,h)*dot(p,p)*dot(a,a)


def check_coefficients(small, large):
    # Unit-energy profile, area measured through the positive trace.
    # Small windows have prescribed zero area. Dilating the profile by
    # r multiplies the gradient energy by r and the area by r^2.
    # For near-full windows the boundary forcing is 2r^2, energy r.
    # Use first differences at equidistant points around 1.
    t = F(1,17)
    r, s = 1+t, 1-t
    area = r*r-s*s
    assert (r-s)/area == small
    assert -((r-2*r*r)-(s-2*s*s))/area == large


if __name__ == '__main__':
    n=0
    for i,j,k,l in product(range(-2,3), repeat=4):
        check_translation([F(i),F(j),F(0)], [F(k,19),F(l,19),F(i-j,13)],
                          [F(i+k,5), F(l-j,7), F(3)])
        n+=1
    print('Paired translation identities',n)
    check_coefficients(F(1,2),F(3,2))
    print('Normalized positive-trace penalties',F(1,2),F(3,2))
    bad=[(-F(1,2),F(3,2)),(F(1,2),-F(3,2)),(F(1,2),F(1,2)),(F(1),F(3))]
    for vals in bad:
        try:
            check_coefficients(*vals)
        except AssertionError:
            continue
        raise RuntimeError('A false coefficient pair passed')
    print('Altered coefficient pairs rejected',len(bad))
    # A bisector of two unit vectors x,y passes through zero.
    # Its reflection must exchange x,y. Orientation by a nonzero
    # first moment should favor precisely the larger dot product.
    m = [F(1), F(-2), F(3)]
    pts = []
    for p,q in product(range(-2,3),repeat=2):
        den=1+p*p+q*q
        pts.append([F(2*p,den),F(2*q,den),F(den-2,den)])
    count=0
    for x,y in product(pts,repeat=2):
        if x == y:
            continue
        n=[b-a for a,b in zip(x,y)]
        z=[a-2*dot(x,n)*b/dot(n,n) for a,b in zip(x,n)]
        assert z == y and dot(m,n)==dot(m,y)-dot(m,x)
        count+=1
    print('Sphere bisectors and orientation', count)
