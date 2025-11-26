import numpy as np
import matplotlib.pyplot as plt
from matplotlib.gridspec import GridSpec

def plot_rose_curves(M, N, figsize=(15, 10)):
    
    fig = plt.figure(figsize=figsize)
    gs = GridSpec(N, M, figure=fig)
    
    phi = np.linspace(0, 2 * np.pi, 1000)
    
    a = 1
    
    for m in range(1, M + 1):
        for n in range(1, N + 1):
            k = m / n
            
            rho = a * np.sin(k * phi)
            
           
            ax = fig.add_subplot(gs[n-1, m-1], projection='polar')
            
         
            ax.plot(phi, rho, 'b-', linewidth=1.5)
            
          
            ax.set_title(f'm={m}, n={n}\nk={k}', fontsize=10, pad=5)
            
          
            ax.set_yticklabels([])
            
            ax.set_ylim(0, 1)
    
    plt.suptitle(f'Rose Curves: ρ = sin((m/n)φ)\nTable: m=1,...,{M} (columns), n=1,...,{N} (rows)', 
                 fontsize=16, y=0.95)
    
    plt.tight_layout()
    plt.show()

plot_rose_curves(M=4, N=4)