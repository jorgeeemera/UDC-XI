def fact(n):
    if n==0: #dentro de la función
        return 1 #dentro del if
    else:
        return n*fact(n-1)
n = int(input("Enter a natural number ")) #fuera de la función y del if
print("Its factorial is", fact(n))

#type(n) te dice de que tipo es esa variable
