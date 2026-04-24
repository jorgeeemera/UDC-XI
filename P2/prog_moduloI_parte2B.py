import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import convolve
from scipy.special import erfc

# ======= Parámetros ============================
N = 10           # Periodo de símbolo
L = 10000        # Número de bits a transmitir
EbNodB = 2       # Eb/No en dB
tipopulso = 1    # Tipo de pulso 1 (rectangular)

print(f"Duración del pulso: {N}")
print(f"Número de bits: {L}")

# Eb/No en dB
EbNo = 10 ** (EbNodB / 10)
print(f"Eb/N0 (dB): {EbNodB}")
print(f"Eb/N0: {EbNo}")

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

# ======= Filtro adaptado ======================
h = pulso[::-1]  # h(n) = p(-n)

# =================== Generación del ruido =======================
No = Eb / EbNo
ruido = np.sqrt(No / 2) * np.random.randn(N * L)

# =================== Generación de los bits ========================
bits = np.random.randint(0, 2, L)

# =================== Modulación ============================
senal_modulada = np.zeros(N * L)
for k, bit in enumerate(bits):
    if bit == 0:
        senal_modulada[k*N:(k+1)*N] = 1
    else:
        senal_modulada[k*N:(k+1)*N] = -1

# =================== Canal con ruido ============================
senal_recibida = senal_modulada + ruido

# ======= Bucle de demodulación ===============================
bits_rec = np.zeros(L, dtype=int)

for k in range(L):
    segmento = senal_recibida[k*N:(k+1)*N]
    y = convolve(segmento, h)
    indice_medio = len(y) // 2
    valor_muestra = y[indice_medio]
    bits_rec[k] = 0 if valor_muestra > 0 else 1

# ======= Probabilidades de error ===========================
pe_teo = erfc(np.sqrt(EbNo)) / 2
pe_real = np.mean(bits_rec != bits)

print(f"Eb/N0 (dB): {EbNodB}")
print(f"Probabilidad de error real: {pe_real}")
print(f"Probabilidad de error teórica: {pe_teo}")

# =================== Representación opcional ====================
num_bits_representar = 10
plt.figure()
plt.plot(senal_modulada[:num_bits_representar*N], 'r', label='Señal modulada')
plt.plot(senal_recibida[:num_bits_representar*N], color='dodgerblue', label='Señal recibida')
plt.title("Señal modulada y recibida (primeros 10 bits)")
plt.xlabel("Muestras")
plt.ylabel("Amplitud")
plt.grid(True)
plt.legend()
plt.show()
