import numpy as np
# =================== Funciones de codificación y decodificación =========================
def encode_bits(bits, G):
    """
    Codifica una secuencia de bits usando la matriz generadora G (sistemático).
    bits : array 1D de bits (longitud múltiplo de k)
    G    : matriz generadora k x n
    Devuelve: array codificado
    """
    bits = np.array(bits, dtype=int)
    k, n = G.shape
    if len(bits) % k != 0:
        raise ValueError("La longitud de bits debe ser múltiplo de k")
    
    encoded = []
    for i in range(len(bits)//k):
        blk = bits[i*k:(i+1)*k]
        codeword = blk @ G % 2
        encoded.append(codeword)
    return np.concatenate(encoded)

def decode_bits(bits_rec, H, k):
    """
    Decodifica bits codificados usando la matriz de comprobación H.
    bits_rec : array 1D recibido
    H        : matriz de comprobación ((n-k) x n)
    k        : número de bits de información por bloque
   Devuelve: bits decodificados
    """
    bits_rec = np.array(bits_rec, dtype=int)
    n = H.shape[1]
    
    # Tabla de síndromes para corrección de 1 bit
    syndrome_table = {tuple(H[:, i]): i for i in range(n)}
    
    decoded = []
    for i in range(len(bits_rec)//n):
        blk = bits_rec[i*n:(i+1)*n].copy()
        s = tuple(H @ blk % 2)
        if any(s):
            pos = syndrome_table.get(s)
            if pos is not None:
                blk[pos] ^= 1  # corregir error de 1 bit
        decoded.append(blk[:k])  # primeros k bits = información
    return np.concatenate(decoded)
