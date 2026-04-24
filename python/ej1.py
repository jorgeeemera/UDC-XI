import matplotlib.pyplot as plt # importar pyplot
import numpy as np # importar numpy
plt.close('all') # cerrar figuras
a = np.array([0, 0.5, 1, 1.5, 2, 1.5, 1, 0.5, 0]) # array concatenado señal triángulo
t = np.arange(1, 10) # t = 1:9
plt.figure(1) # representa la señal como continua
plt.plot(t, a)
plt.stem(t, a, 'r', basefmt=" ") # representar señal discreta
plt.xlabel('tiempo') # nombre eje x de la figura
plt.ylabel('Amplitud') # nombre eje y de la figura
plt.title('Ejemplo 1') # título a la figura
plt.show()