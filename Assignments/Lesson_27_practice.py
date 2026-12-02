#Lesson_27_practice

import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path
#%matplotlib inline
style_path = Path(__file__).resolve().parents[2] / "include" / "notebook.mplstyle"
plt.style.use(str(style_path))
#%config InlineBackend.figure_format = 'retina'
colors = ["#2078B5", "#FF7F0F", "#2CA12C", "#D72827", "#9467BE", "#8C574B",
            "#E478C2", "#808080", "#BCBE20", "#17BED0", "#AEC8E9", "#FFBC79", 
            "#98E08B", "#FF9896", "#C6B1D6", "#C59D94", "#F8B7D3", "#C8C8C8",]


#Better Quadrature w/ Simpson's rule

def simpsons_rule(f,x,*params):
    '''The trapezoidal rule for numerical integration of f(x) over x.'''
    a,b = x[0],x[-1]
    Δx = x[1] - x[0]
    N = x.size
    
    #I = (f(a,*params) + f(b,*params))/3.0
    #I += (4.0/3.0)*np.sum([f(a + j*Δx,*params) for j in range(1,N,2)])
    #I += (2.0/3.0)*np.sum([f(a + j*Δx,*params) for j in range(2,N,2)])
    
    I = (f(a,*params) + f(b,*params))/3.0
    I += (4.0/3.0)*sum([f(a+i*Δx,*params) for i in range(1,N,2)])
    I += (2.0/3.0)*sum([f(a+i*Δx,*params) for i in range(2,N,2)])
    
    return Δx*I


#Challenge is use Simpson's rule to eval error function in range [0,1] + compare w/ exact result. (keep Delta_x fixed for each value of x)
from scipy.constants import pi as  π
from scipy.special import erf

def erf_kernel(t):
    return np.exp(-t**2)

Δx = 0.001
x = np.linspace(0,1,20)
erf_approx = np.zeros_like(x)

for j,cx in enumerate(x[1:], start=1):
    n_panels = int(round(cx/Δx))
    integration_x = Δx*np.arange(n_panels+1)
    erf_approx[j] = (2.0/np.sqrt(π))*simpsons_rule(erf_kernel,integration_x)

# plot the results and compare with the 'exact' value
plt.plot(x,erf_approx,'o', mec=colors[0], mfc=colors[0], mew=1, ms=8, label="Simpson's Rule")
erf_exact = erf(x)
plt.plot(x,erf_exact,'-', color=colors[1], label="Exact")
plt.legend(loc='lower right')
plt.xlabel('x')
plt.ylabel('erf(x)')
print("Maximum absolute error:", np.max(np.abs(erf_approx-erf_exact)))
plt.show()




#Infinite Intergrals
def f(x):
    return 1.0/np.sqrt(x**4 + 1)

def g(y):
    return 1.0/np.sqrt(y**4 + (1-y)**4)

y = np.linspace(0,1,100000)
print(simpsons_rule(g,y))

from scipy import integrate
print(integrate.quad(f, 0, np.inf))
