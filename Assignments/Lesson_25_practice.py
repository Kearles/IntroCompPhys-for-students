# Lesson_25_practice

import matplotlib.pyplot as plt
import numpy as np



colors = plt.rcParams['axes.prop_cycle'].by_key()['color']

#Simultaneous Over Relaxion
def SOR_update(V,α,mask):
    '''Update the potential according to the Simultaneous-Over-Relaxation method.'''
    
    # here we use a mask which tells us which elements should be updated
    ΔV = 0.0
    for i in range(mask.shape[0]):
        for j in range(mask.shape[1]):
            if mask[i,j]:
                V_old = V[i,j]
                V[i,j] = (α/4)*(V[i-1,j] + V[i+1,j] + V[i,j+1] + V[i,j-1]) + (1-α)*V_old
                ΔV += abs(V_old-V[i,j])

    return ΔV

#Making a box within a box
fig,ax = plt.subplots(1,1, figsize=(7,7))
ax.axis('off')
ax.plot((-1,-1),(-1,1),'k', lw=15)
ax.plot((1,1),(-1,1),'k', lw=15)
ax.plot((-1,1),(1,1),'k', lw=15)
ax.plot((-1,1),(-1,-1),'k', lw=15)

ax.plot((-0.2,-0.2),(-0.2,0.2),'r', lw=10)
ax.plot((0.2,0.2),(-0.2,0.2),'b', lw=10)
ax.plot((-0.2,0.2),(0.2,0.2),'r', lw=10)
ax.plot((-0.2,0.2),(-0.2,-0.2),'r', lw=10)

cV = [0,0,0,0]
for i,loc in enumerate([(-1.2,0),(0,-1.2),(1.2,0),(0,1.05)]):
    ax.text(*loc,r'$V=%d$'%cV[i], fontsize=20, ha='center')

ax.text(0,0.28,r'$V=1$', fontsize=20, ha='center')
ax.text(0.5,0.0,r'$V=-1$', fontsize=20, va ='center', ha='center')

ax.set_aspect('equal')
plt.show()

#Initializing potential

def init(N):
    '''Initialize the potential with boundary conditions.'''

    # the potential
    V  = np.zeros([N,N])
    
    # the mask
    mask = np.ones([N,N], dtype=int)

    # set the boundary conditions 
    box_min = int(N/2) - int(0.5*N/5)
    box_max = int(N/2) + int(0.5*N/5)
    
    V[box_min:box_max,box_min] = 1
    V[box_min:box_max,box_max] = -1
    V[box_min,box_min:box_max] = 1
    V[box_max,box_min:box_max] = 1
        
    # set the mask
    mask[box_min:box_max,box_min] = 0
    mask[box_min:box_max,box_max] = 0
    mask[box_min,box_min:box_max] = 0
    mask[box_max,box_min:box_max] = 0
    mask[:,0] = 0
    mask[:,-1] = 0
    mask[0,:] = 0
    mask[-1,:] = 0

    return V,mask

# Iteration until convergence
from matplotlib import animation,rc
from IPython.display import HTML
rc('animation', html='jshtml')

# the number of lattice points in the x and y direction
N = 51

# the tolerance for convergence
ϵ = 1.0E-5

# the over-relaxation parameter
α = 1.5

# initialize 
V,mask = init(N)

# Plot the initial configuration
fig = plt.figure(figsize=(7,4))
plt.xlabel('x')
plt.ylabel('y')
ims = [[plt.imshow(V, cmap=plt.get_cmap('bwr'), animated=True)]]
cb = plt.colorbar(label='Electric Potential', pad=0.1)


# Iterate until convergence
n = 0
ΔV = 1.0

while ΔV/(N*N) > ϵ:
    ΔV = SOR_update(V,α,mask)
    
    # plot the intermediate results
    if n < 200:
        ims.append([plt.imshow(V, extent=[-1,1,-1,1], cmap=plt.get_cmap('bwr'), animated=True)])
        
    if n > 1000: 
        break
    n+= 1

print("ΔV = %8.5E in %d steps" % ((ΔV/N**2),n))
# animate the final result
anim = animation.ArtistAnimation(fig, ims, interval=10, blit=False, repeat_delay=1, repeat=True)
plt.show()

#Challenge: Find the potential due to a single charge at the origin with q= varepsilon_0 thus rho(0,0,0) = q / Delta^3 = varepsilon_0 / Delta^2

def init_poisson(N,Δ):
    '''Initialize the potential with boundary conditions.'''

    # midpoint
    mid = int(N/2)
    
    # potential, charge density and mask
    V  = np.zeros([N,N,N],dtype=float)
    ρ = np.zeros_like(V)
    mask = np.ones([N,N,N],dtype=int)
    
    ###
    # INITIALIZE MASK
    ### 
    mask[0, :, :] = 0
    mask[-1, :, :] = 0
    mask[:, 0, :] = 0
    mask[:, -1, :] = 0
    mask[:, :, 0] = 0
    mask[:, :, -1] = 0

    # INITIALIZE ρ
    mid = N // 2
    ρ[mid, mid, mid] = ϵ / Δ**2
    
    
    pass
    return V,ρ,mask

def SOR_update_3D(V,ρ,α,Δ,mask):
    '''Update the potential according to the Simultaneous-Over-Relaxation method.'''
    
    # here we use a mask which tells us which elements should be updated
    ΔV = 0.0
    for i in range(mask.shape[0]):
        for j in range(mask.shape[1]):
            for k in range(mask.shape[2]):
                if mask[i,j,k]:
                    V_old = V[i,j,k]
                    neighbors = (
                        V[i-1,j,k] + V[i+1,j,k]
                        + V[i,j-1,k] + V[i,j+1,k]
                        + V[i,j,k-1] + V[i,j,k+1]
                    )
                    source = ρ[i,j,k] * Δ**2 / ϵ
                    V_new = (α/6)*(neighbors + source) + (1-α)*V_old
                    V[i,j,k] = V_new
                    ΔV += abs(V_old-V_new)
    return ΔV

# the number of lattice points in each direction
N = 11

# box and grid size
L = 1
Δ = L/N

# the tolerance for convergence
ϵ = 1.0E-5

# the over-relaxation parameter
α = 1.5

# initialize 
V,ρ,mask = init_poisson(N,Δ)

# Iterate until convergence
n = 0
ΔV = 100.0
while ΔV/(N**3) > ϵ:
    ΔV=SOR_update_3D(V,ρ,α,Δ,mask)
    if n < 200:
            ims.append([plt.imshow(V[:, :, N//2], extent=[-1,1,-1,1], cmap=plt.get_cmap('bwr'), animated=True)])
            
    if n > 1000: 
            break
    n+= 1

print("ΔV = %8.5E in %d steps" % ((ΔV/N**3),n))

# plot the final result as a contour plot
X,Y = np.meshgrid(np.linspace(-L/2,L/2,N), np.linspace(-L/2,L/2,N))
cs = plt.contourf(X,Y,np.transpose(V[:,:,int(N/2)]),10,cmap=plt.get_cmap('bwr'))
cb = plt.colorbar(label='Electric Potential', pad=0.1)
plt.xlabel('x')
plt.ylabel('y')
#plt.axes().set_aspect('equal')
plt.show()
