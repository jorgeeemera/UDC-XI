import matplotlib.pyplot as plt
import numpy as np
x = np.arange(0, 10, 1) # Valores discretos para el eje X
y = np.sin(x) + x / 5 # Valores para el eje Y
plt.stem(x, y) # Crear el gráfico de valores discretos (stem plot)
#plt.plot(x,y)
plt.show()