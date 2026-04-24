import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import convolve

# ======= Parámetros ============================
N = 10          # Periodo de símbolo
L = 1000        # Número de bits a transmitir
EbNodB = 10     # Eb/No en dB
tipopulso = 2   # Tipo de pulso

print(f"Duración del pulso: {N}")
print(f"Número de bits: {L}")

# Eb/No en dB
EbNo = 10 ** (EbNodB / 10)
print(f"EbN0 (dB): {EbNodB}")
print(f"EbN0: {EbNo}")

# ======== Generación del pulso ====================
def u(n):
    return np.where(n >= 0, 1, 0)

n = np.arange(N)
if tipopulso == 1:
    pulso = u(n) - u(n - N)
elif tipopulso == 2:
    pulso = u(n) - u(n - N//5)

# =========== Energía del pulso ====================
Eb = np.sum(pulso ** 2)
print(f"Eb: {Eb}")
EbdB = 10*np.log10(Eb)
print(f"Eb (dB): {EbdB}")

# ======= Filtro adaptado y su salida ======================
h = pulso[::-1]              # Respuesta al impulso del filtro adaptado h(n) = p(-n)
salida = convolve(pulso, h)  # Salida del filtro adaptado: y(n) = p(n) * h(n)

# ======= Ejes de tiempo ===================================
n_pulso = np.arange(len(pulso))
n_h = np.arange(len(h))
n_salida = np.arange(len(salida))

# ======= Representación en subplots =======================
plt.figure(figsize=(10, 8))

plt.subplot(3, 1, 1)
plt.plot(n_pulso, pulso, 'b')
plt.title('Pulso p(n)')
plt.grid(True)

plt.subplot(3, 1, 2)
plt.plot(n_h, h, 'b')
plt.title('Respuesta al impulso del filtro adaptado h(n)=p(-n)')
plt.grid(True)

plt.subplot(3, 1, 3)
plt.plot(n_salida, salida, 'r')
plt.title('Salida del filtro adaptado y(n)=p(n)*h(n)')
plt.grid(True)

plt.tight_layout()
plt.show()

# ======= Información útil ===========================
max_idx = np.argmax(salida)
print(f"Máximo de la salida en n = {max_idx}, valor = {salida[max_idx]:.4f}")
print(f"Punto inicial: n=0 | Punto final: n={len(salida)-1}")

'''
# =================== Generación del ruido =======================
No = Eb / EbNo
ruido = np.sqrt(No / 2) * np.random.randn(N * L)

# =================== Generación de los bits ========================
bits = np.array([0] + list((np.random.rand(L - 1) < 0.5).astype(int)))

# =================== Modulación ============================
senal_modulada = np.zeros(N * L)
for k, bit in enumerate(bits):
    if bit == 0:
        senal_modulada[k*N:(k+1)*N] = 1
    else:
        senal_modulada[k*N:(k+1)*N] = -1

# =================== Canal con ruido ============================
senal_recibida = senal_modulada + ruido

# =================== Representar señal modulada y recibida ============================
num_bits_representar = 10
plt.figure()
plt.plot(senal_modulada[:num_bits_representar*N], label='Señal modulada')
plt.plot(senal_recibida[:num_bits_representar*N], label='Señal recibida')
plt.title("Señal modulada y recibida (primeros 10 bits)")
plt.xlabel("Muestras")
plt.ylabel("Amplitud")
plt.grid(True)
plt.legend()
plt.show()
'''
