#Lesson_29_practice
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


#Challenge is to make a Linear Congruential Generator(LCG) with a = 16807 c = 0 m = 2^31 -1 seed = 332. Pseudorandom uniform numbers of length N=1000 on [0,1]

def lcg_rand(a,c,m,seed,N=1):
    '''A linear congruential pseudrandom number generator'''
    
    x_n = np.empty(N) 
    x_0 = seed

    for i in range(N):
        x_0 = (a * x_0 + c) % m
        x_n[i] = x_0 / m

    return x_n
x = lcg_rand(a=16807, c=0, m=2**31 - 1, seed=332, N=1000)
print(x)

# the histogram of the data
n, bins, patches = plt.hist(x, bins=20, density=True, ec='w')
plt.xlabel('x')
plt.ylabel('p(x)')
plt.show()

#Optimal values for LCG

a,c,m,seed = 1664525,1013904223,2**32,13523
x = lcg_rand(a,c,m,seed,10000)

print(np.average(x),np.std(x))

#Visual ispection for correlations
plt.figure(figsize=(5,5))
plt.plot(x[:-1],x[1:],'o', ms=3, mew=0)
plt.xlabel(r'$x_i$')
plt.ylabel(r'$x_{i+1}$')
plt.show()

#Tower Sampling
#cumulative probability
# Suppose we have 6 outcomes (eg. an unfair die) with the following propbabilites 
p = [0.22181816, 0.16939565, 0.16688735, 0.06891783, 0.19622408, 0.17675693]

# generate the CDF
P = [np.sum(p[:i+1]) for i in range(len(p))]

plt.plot(P)
plt.xlabel('n')
plt.ylabel('P(n)')
plt.title('Cumulative Probability Distribution')
plt.show()

# Generate N random numbers sampled according to the tower, searchsorted is *fast*
N = 1000000
events = np.searchsorted(P,np.random.random(N))
plt.plot(p,'o', mec='None')
plt.hist(events, bins=len(p), density=True, range=(-0.5,len(p) - 0.5), ec='w')
plt.xlabel('x')
plt.ylabel('p(x)')
plt.xlim(-0.5,5.5)
plt.title('Tower Sampling')
plt.show()