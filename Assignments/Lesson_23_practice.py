#Lesson_23_practice

import matplotlib.pyplot as plt
import numpy as np

colors = plt.rcParams['axes.prop_cycle'].by_key()['color']



#Challenge: Consider f(x) = ln(x). Compare the forward and centered derivative of f(x) on x in [2,3] with the exact result using 
# Delta x = 0.1.
N = 10
delta_x = 0.1
x = np.linspace(2, 3, 11)
def f(x):
    return np.log(x)

def df(f,x,delta_x):
    '''Compute the forward, centered and 2nd derivative of f = ln(x)'''
    dff = (f(x + delta_x) - f(x)) / delta_x #forward derivative
    dcf = (f(x + delta_x) - f(x - delta_x)) / (2 * delta_x) #center derivative
    d2f = (f(x + delta_x) - 2*f(x) + f(x - delta_x)) / delta_x**2 #2nd derivative

  



    pass
    return dff,dcf,d2f

N = 10
x = np.linspace(2,3,N)
dff,dcf,d2f = df(f,x,delta_x)

fig, axes = plt.subplots(1,2,sharex=True, sharey=False, squeeze=True, figsize=(9,4))
fig.subplots_adjust(wspace=0.5)

axes[0].plot(x,1/x, lw=1.5, label=r'$1/x$')
axes[0].plot(x,dff,'s', mfc='None', ms=5, label='Forward Deriv.')
axes[0].plot(x,dcf,'o', mfc='None', ms=5, label='Centered Deriv.')

axes[0].set_ylabel("f'(x)")
axes[0].set_xlabel('x')
axes[0].legend(handlelength=1)
axes[0].set_xlim(2,3)

axes[1].plot(x,-1/(x*x), lw=1.5, label=r'$-1/x^2$')
axes[1].plot(x,d2f,'o', mfc='None', ms=5, label='2nd Centered Deriv.')
axes[1].set_xlabel('x')
axes[1].set_ylabel("f''(x)")
axes[1].legend(loc='lower right', handlelength=1)
plt.show()