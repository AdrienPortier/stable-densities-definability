"""Growth of the coefficients of three expansions (Figure 2 of the article): |a|^(1/n)."""
from mpmath import mp,mpf,gamma,sin,cos,pi,quad,log,exp,factorial,inf,im,mpc,diff
mp.dps=40
def out(l): print(' '.join('(%d,%.4f)'%z for z in l))
# Cauchy: x f(x) = sum a_n x^{-n}, 1/pi sum (-1)^(j-1) x^{1-2j}
out([(n,float((1/pi)**(mpf(1)/n))) for n in range(1,41,2)])
# alpha=3/2, beta=0: a_n = (1/pi)(-1)^(n-1) Gamma(alpha n+1)/n! sin(n pi alpha/2) for the variable x^(-alpha)
a=mpf(3)/2; c=[(n,(1/pi)*gamma(a*n+1)/factorial(n)*abs(sin(n*pi*a/2))) for n in range(1,41)]
out([(n,float(v**(mpf(1)/n))) for n,v in c if n%4])  # the coefficient is 0 if 4 divides n
# alpha=1, beta=1: c_n = (1/(pi n!)) Im int e^-xi xi^n (2i-k log xi)^n
k=2/pi; mp.dps=30
L=[]
for n in range(1,41):
    g=lambda s:exp(-exp(s)+(n+1)*s)*(mpc(0,2)-k*s)**n
    v=im(quad(g,[-60,-30,-10,-3,0,2,3,4,5,6,8]))/(pi*factorial(n)); L.append((n,float(abs(v)**(mpf(1)/n))))
out(L)
