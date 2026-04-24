import numpy as np
import matplotlib.pyplot as plt
# Parámetros
vini = 1
vfin = 10
# Representar señal
x = np.arange(vini, vfin + 1)
y1 = x
y2 = x**2
y3 = np.exp(x)
y4 = np.exp(x[::-1])
# Divide la figura en una matriz 2x2
plt.figure()
# subplot(221); el 1 indica que va a dibujar en el espacio 1
plt.subplot(2, 3, 1) # (rows, columns, panel_number)
plt.plot(x, y1)
plt.xlabel('Eje x')
plt.ylabel('Eje y')
plt.title('Señal 1: y = x')
# subplot(222); Espacio 2
plt.subplot(2, 3, 2)
plt.plot(x, y2)
plt.xlabel('Eje x')
plt.ylabel('Eje y')
plt.title('Señal 2: y = x^2')
# subplot(223); Espacio 3
plt.subplot(2, 3, 3)
plt.plot(x, y3)
plt.xlabel('Eje x')
plt.ylabel('Eje y')
plt.title('Señal 3: y = exp(x)')
# subplot(224); Espacio 4
plt.subplot(2, 3, 4)
plt.plot(x, y4)
plt.xlabel('Eje x')
plt.ylabel('Eje y')
plt.title('Señal 4: y = exp(x_reversed)')
plt.tight_layout()
plt.show()