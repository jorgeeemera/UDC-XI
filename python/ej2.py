import numpy as np
import matplotlib.pyplot as plt

# Parámetros
vini = 1
vfin = 10
tiposen = 1 # Elegir tipo de señal

# Representar señal
if tiposen == 1:
    x = np.arange(vini, vfin + 1)
    y = x
elif tiposen == 2:
    x = np.arange(vini, vfin + 1)
    y = x**2 # elevando al cuadrado
elif tiposen == 3:
    x = np.arange(vini, vfin + 1)
    y = np.exp(x) # exponencial
elif tiposen == 4:
    x = np.arange(vini, vfin + 1)
    y = np.exp(x[::-1]) # invertir el vector
else:
    print("Tipo de señal no reconocido.")
    x = 0*np.arange(vini,vfin)
    y = 0*np.arange(vini,vfin)

# Plotting
plt.plot(x, y)
plt.xlabel('Eje x')
plt.ylabel('Eje y')
plt.title(f'Tipo de señal: {tiposen}') # Título
plt.grid(True) # Añadir grid
plt.show()
