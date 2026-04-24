import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import convolve

# ======= Parámetros ============================
N = 10          # Periodo de símbolo
L = 1000        # Número de bits a transmitir
EbNodB = 10      # Eb/No en dB
tipopulso = 2   # Tipo de pulso

print(f"Duración del pulso: {N}")
print(f"Número de bits: {L}")

# Eb/No en dB
EbNo = 10 ** (EbNodB / 10)

print(f"EbN0 (dB): {EbNodB}")
print(f"EbN0: {EbNo}")

# ======== Generación del pulso ====================
# Definición de la función escalón unitario
def u(n):
    return np.where(n >= 0, 1, 0)

n = np.arange(N)
if tipopulso == 1:
    pulso = u(n) - u(n-N)
elif tipopulso == 2:
        pulso = u(n) - u(n-N/5)
    
# =========== Energía del pulso ====================
Eb = np.sum(pulso ** 2)
print(f"Eb: {Eb}")
EbdB = 10*np.log10(Eb)
print(f"Eb (dB): {EbdB}")

# ============= Representar el pulso ==================
#plt.figure(1)
#plt.plot(pulso)
#plt.axis([0, N - 1, 0, 2])
#plt.title('Pulso')

# ============== FFT y centrado en frecuencia==================
Lf = 1024
Pulso_f = np.fft.fft(pulso, Lf)   # númer de puntos (potencia de 2) para ver mejor el espectro
Pulso_f = np.fft.fftshift(Pulso_f)  # centra la frecuencia en cero

# Eje de frecuencias normalizado
freqs = np.fft.fftfreq(Lf)   # eje de frecuencias
freqs = np.fft.fftshift(freqs)

# =================== Representar FFT del pulso ==================
#plt.figure(2)
#plt.plot(freqs, np.abs(Pulso_f))
#plt.title("Espectro del pulso")
#plt.xlabel("Frecuencia normalizada")
#plt.ylabel("|P(f)|")
#plt.grid(True)
#plt.show()


# =================== Generación del ruido =======================
No = Eb / EbNo
ruido = np.sqrt(No / 2) * np.random.randn(N * L)

# =================== Generación de los bits ========================
bits = np.array([0] + list((np.random.rand(L - 1) < 0.5).astype(int)))

# =================== Modulación ============================
# Añadir la parte de asignar forma de onda a cada bit (señal modulada)
# bit 1 -> pulso negativo       bit 0 -> pulso positivo
senal_modulada = np.zeros(N * L)
for k, bit in enumerate(bits):
    if bit == 0:
        senal_modulada[k*N:(k+1)*N] = 1      # añadir N valores +1
    else:
        senal_modulada[k*N:(k+1)*N] = -1     # añadir N valores -1

# =================== Canal con ruido ============================
# Añadir la parte de sumar el ruido a la señal modulada (señal modulada con ruido)
senal_recibida = senal_modulada + ruido    # señal recibida

# =================== Representar ============================
# Añadir la parte de representar la señal modulada (solo para 10 bits)
# y la señal modulada con ruido
# =================== Representar ============================
# Figura 1: pulso normal
plt.figure(1)
plt.plot(pulso, color='blue')
plt.axis([0, N - 1, 0, 2])
plt.title('Pulso')
plt.grid(True)

# Figura 2: señal modulada y recibida
num_bits_representar = 10
plt.figure(2)
plt.plot(senal_modulada[:num_bits_representar*N], color='blue', label='Señal modulada')
plt.plot(senal_recibida[:num_bits_representar*N], color='red', label='Señal recibida')
plt.title("Señal modulada y recibida (primeros 10 bits)")
plt.xlabel("Muestras")
plt.ylabel("Amplitud")
plt.grid(True)
plt.legend()
plt.xticks(np.arange(0, num_bits_representar*N, 10))
plt.show()

