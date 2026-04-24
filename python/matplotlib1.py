import matplotlib.pyplot as plt
fig, axes = plt.subplots(2, 2) # Divide la figura en 2x2 subfiguras, devuelve la figura completa (fig) y una matriz de axes
axes[0, 0].plot([0, 1], [0, 1]) # Activa y dibuja en el subplot superior izquierdo (fila 0, columna 0)
axes[0, 0].set_title('Subplot 1')
axes[1, 1].plot([0, 1], [1, 0], 'r--') # Activa y dibuja en el subplot inferior derecho (fila 1, columna 1)
axes[1, 1].set_title('Subplot 4')
plt.show() # Si se pone el mismo axes para dos figuras diferentes estas se solaparán por defecto