import numpy as np
#z = list(range(0,40))
#y = [4,5,6]
#z[6:9]
#x = z+z
#print(x)

#z = np.arange(1, 41) # array([1 2 ... 40])
#y = np.arange(1, 41) # array([1 2 ... 40])

Z = np.random.rand(20, 40)
X = np.random.rand(20, 40)
# Z @ X -> producto de matrices
# Z @ X.T -> Z * X traspuesta
# Y = Z @ X.T -> Z * X
# Y.shape
# Y.conj()
# Z * X -> multiplicar elemento a elemento
# Z[0, :] acceder a la primera columna
# Z[:, 0] acceder a la primera fila