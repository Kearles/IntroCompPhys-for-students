#Lesson_24_practice

import matplotlib.pyplot as plt
import numpy as np

colors = plt.rcParams['axes.prop_cycle'].by_key()['color']

#Potential in a Box

#plt.axis('off')
fig,ax = plt.subplots(1,1)
ax.plot((-1,-1),(-1,1),'b', lw=15)
ax.plot((1,1),(-1,1),'r', lw=15)
ax.plot((-1,1),(1,1),'k', lw=15)
ax.plot((-1,1),(-1,-1),'k', lw=15)

V = [-1,0,1,0]
for i,loc in enumerate([(-1.5,0),(0,-1.5),(1.5,0),(0,1.25)]):
    ax.text(*loc,r'$V=%d$'%V[i], fontsize=20, horizontalalignment='center')
ax.set_aspect('equal')
ax.axis('off');

#First, initialize potential

def init(N):
    '''Initialize the potential with boundary conditions.'''

    # the potential
    V  = np.zeros([N,N])

    # set the boundary conditions 
    V[:,0] = -1.0
    V[:,-1] = 1.0
    
    # create the copy
    Vp = np.copy(V)

    return V,Vp

#Second, preform the Jacobi Update

def jacobi_update(V,Vp):
    '''Update the potential according to the Jacobi method.'''
    
    ΔV = 0.0
    for i in range(1,V.shape[0]-1):
        for j in range(1,V.shape[1]-1):
            Vp[i,j] = 0.25*(V[i-1,j] + V[i+1,j] + V[i,j+1] + V[i,j-1])
            ΔV += abs(Vp[i,j]-V[i,j])

    return ΔV

#Third, Iterate until Convergance

# the number of lattice points in the x and y direction
N = 50

# the tolerance for convergence
ϵ = 1.0E-5

# initialize 
V,Vp = init(N)

# Plot the initial configuration
fig = plt.figure(figsize=(8,5))
plt.title('Initial Configuration')
im = plt.imshow(1.0*V, extent=[-1,1,-1,1], cmap='bwr', rasterized=True)
plt.xlabel('x')
plt.ylabel('y')
cb = plt.colorbar(label='Electric Potential', pad=0.1)

# Iterate until convergence
n = 0
ΔV = 1.0

while ΔV/(N*N) > ϵ:
    ΔV = jacobi_update(V,Vp)
    ΔV += jacobi_update(Vp,V)
    n+= 1

# plot the final converged potential
fig = plt.figure(figsize=(8,5))
plt.title('Converged Potential')
im = plt.imshow(1.0*V, extent=[-1,1,-1,1], cmap='bwr', rasterized=True)
plt.xlabel('x')
plt.ylabel('y')
cb = plt.colorbar(label='Electric Potential', pad=0.1)

# plot equipotential lines
fig = plt.figure(figsize=(5,5))
X,Y = np.meshgrid(np.linspace(-1.0,1.0,N),np.linspace(-1.0,1.0,N))
cs = plt.contour(X,Y,V,20, cmap='bwr')
plt.xlabel('x')
plt.ylabel('y')
plt.clabel(cs, inline=1, fontsize=12)
plt.title('Equipotential Lines')
"""plt.close('all')"""
plt.show()

print("ΔV = %8.5E in %d steps" % ((ΔV/N**2),n))

#Visualizing Relaxation with Animation

from matplotlib import animation, rc
from IPython.display import HTML
rc('animation', html='jshtml')

# initialize 
N = 50
V,Vp = init(N)

# Plot the initial configuration
fig = plt.figure(figsize=(12,8))
im = plt.imshow(V, extent=[-1,1,-1,1], cmap='bwr')
plt.xlabel('x')
plt.ylabel('y')
cb = plt.colorbar(label='Electric Potential', pad=0.1)
ims = [[plt.imshow(V, cmap=plt.get_cmap('bwr'), animated=True, rasterized=True)]]

# Iterate until convergence
n = 0
ΔV = 1.0
while ΔV/(N*N) > ϵ:
    ΔV = jacobi_update(V,Vp)
    ΔV += jacobi_update(Vp,V)
    
    # plot the intermediate results
    if n < 200 and not n%2:
        ims.append([plt.imshow(V, extent=[-1,1,-1,1], cmap=plt.get_cmap('bwr'), animated=True, rasterized=True)]);
    print('.',end='')    
    n+= 1

# animate the final result
anim = animation.ArtistAnimation(fig, ims, interval=10);
"""plt.close(fig)"""
plt.show()

V = [-1,0,1,0]

def getE(V):
    '''Compute the electric field using a centered derivative for an isotropic discretization
       equal to 1.'''

    # initialize the E-Field arrays    
    Ex = np.zeros(V.shape)
    Ey = np.zeros_like(Ex)

    #Compute the electric field as the gradient of the potential
    for i in range(1,V.shape[0]-1):
        for j in range(1,V.shape[1]-1):
            Ex[i,j] = -0.5*(V[i,j+1]-V[i,j-1])
            Ey[i,j] = -0.5*(V[i+1,j]-V[i-1,j])

    # Return the electric field
    return Ex,Ey

Ex,Ey = getE(V)
X,Y = np.meshgrid(np.linspace(-1.0,1.0,N),np.linspace(-1.0,1.0,N))
plt.contourf(X,Y,V,50, cmap='bwr')
plt.quiver(X,Y,Ex,Ey)
plt.axis([-1.0,1.0,-1.0,1.0])
plt.xlabel('x')
plt.ylabel('y')
plt.title('Electric Field')
plt.show()

#Scaling and speeding up

def gauss_seidel_update(V):
    '''Update the potential according to the Gauss-Seidel method.'''

    ΔV = 0.0
    for i in range(1,V.shape[0]-1):
        for j in range(1,V.shape[1]-1):
            V_old = V[i,j]
            V[i,j] = 0.25*(V[i-1,j] + V[i+1,j] + V[i,j+1] + V[i,j-1])
            ΔV += abs(V_old - V[i,j])

    return ΔV

# initialize 
N = 100
ϵ = 1.0E-5
V = -1 + 2.0*np.random.random([N,N])
V[:,0] = -1.0
V[:,-1] = 1.0
V[0,:] = 0.0
V[-1,:] = 0.0

# Plot the initial configuration
fig = plt.figure(figsize=(12,8))
im = plt.imshow(V, extent=[-1,1,-1,1], cmap='bwr')
plt.xlabel('x')
plt.ylabel('y')
cb = plt.colorbar(label='Electric Potential', pad=0.1)
ims = [[plt.imshow(V, cmap=plt.get_cmap('bwr'), animated=True, origin='lower', rasterized=True)]]

# Iterate until convergence
n = 0
ΔV = 1.0
while ΔV/(N*N) > ϵ:
    ΔV = gauss_seidel_update(V)
    
    # plot the intermediate results
    if n < 500 and not n%2:
        ims.append([plt.imshow(V, extent=[-1,1,-1,1], cmap=plt.get_cmap('bwr'), animated=True, 
                               origin='lower', interpolation='None', rasterized=True)])
    n+= 1
    print('.',end='')

# animate the final result
anim = animation.ArtistAnimation(fig, ims, interval=10, blit=False, repeat_delay=1, repeat=True)
print("\nΔV = %8.5E in %d steps" % ((ΔV/N**2),n))
plt.show()
