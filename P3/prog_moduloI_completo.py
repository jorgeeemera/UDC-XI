import numpy as np
import matplotlib.pyplot as plt
from scipy.special import erfc
from scipy.signal import convolve
import cod_canal as cc 

# =================== Parámetros =========================
N = 10          # Duración del pulso
L = 1200        # Número de bits de información (múltiplo de k para prueba)
EbNodB = 5      # Eb/N0 en dB
tipopulso = 1   # Tipo de pulso
n = 7           # Parámetros de codificador de canal (n > k)
k = 4     

# ======== Generación del pulso ====================
# Definición de la función escalón unitario
def u(n):
    return np.where(n >= 0, 1, 0)

nt = np.arange(N) #Cambiar n por nt
if tipopulso == 1:
    pulso = u(nt) - u(nt-N)
    pos = N-1 #Posición para el muestreo después del filtro adaptado

# =========== Eb/N0 y Eb ====================
EbNo = 10 ** (EbNodB / 10)
Eb = np.sum(pulso ** 2)
EbdB = 10*np.log10(Eb)

print(f"EbN0: {EbNo}")
print(f"Eb (Eb): {EbdB}")
print(f"Eb: {Eb}")
print(f"EbN0 (dB): {EbNodB}")

# =================== Código lineal sistemático =========================
P = np.array([[1, 1, 1],
              [1, 1, 0],
              [1, 0, 1],
              [0, 1, 1]]) 

G = np.hstack([np.eye(k), P])
H = np.hstack([P.T, np.eye(n - k)])  

print("P:")
print(P)
print("\nMatriz generadora G:")
print(G)
print("\nMatriz de control de paridad H:")
print(H)

# =================== Generación de los bits ===========
bits = np.array([0] + list((np.random.rand(L - 1) < 0.5).astype(int)))
print(f"Bits originales: {bits}")

# =================== Codificación =====================
bits_tx = cc.encode_bits(bits, G)
print(f"Bits codificados: {bits_tx}")

# =================== Modulación =========================
s_mod = np.array([])
for b in bits_tx:
    ps = (int(b == 0) - int(b == 1)) * pulso   # 0 -> +1, 1 -> -1
    s_mod = np.concatenate([s_mod, ps])

# =================== Canal con ruido =========================
R = k / n
No = Eb / (R * EbNo)
ruido = np.sqrt(No/2) * np.random.randn(len(s_mod))
s_rec = s_mod + ruido

# =================== Demodulación =========================
pulsoinv = pulso[::-1]
bits_rec = []
for k_blk in range(0, len(s_rec), N):
    s_conv = convolve(s_rec[k_blk:k_blk + N], pulsoinv, mode='full')
    s_muest = s_conv[pos]
    bits_rec.append(int(s_muest <= 0))
bits_rx = np.array(bits_rec)
print(f"Bits recibidos (demodulados): {bits_rx}")

# =================== Decodificación =========================
bits_decodificados = cc.decode_bits(bits_rx, H, k)
print(f"Bits decodificados: {bits_decodificados}")

# =================== Calcular probabilidad de error  ========
pe_real = np.mean(bits_decodificados != bits)
pe_teo = erfc(np.sqrt(EbNo))/2
pe_teo_cod = 6 * (0.5 * erfc(np.sqrt((2*k/n)*EbNo)/np.sqrt(2)))**2
print(f"Probabilidad de error real: {pe_real}")
print(f"Probabilidad de error teórica: {pe_teo}")
print(f"Probabilidad teórica CON codif: {pe_teo_cod}")

# =================== Representación=========================
Lx = 10
plt.figure()
plt.subplot(211)
plt.plot(s_mod[0:Lx*N-1])
plt.title("Señal modulada (10 bits)")
plt.grid(True)
plt.subplot(212)
plt.plot(s_rec[0:Lx*N-1])
plt.title("Señal recibida con ruido (10 bits)")
plt.grid(True)
plt.tight_layout()
plt.show()