# Tutorial

Se empezará calculando los pesos y puntos de muestreo de los polinomios de Legendre en el intervalo $[-1,1]$

Luego se escalan los parámetros, es decir, los pesos y los puntos de muestreo previamente calculados, al intervalo $[a,b]$ deseado, para la función a integrar se necesita para el intevalo $[0,\pi]$

Con los pesos y puntos de muestreo ya escalado se realizará la sumatoria de la multiplicación entre los pesos y la función a integrar evaluada a los puntos de muestreo. 

## Ejemplo
En un script de Python  utilizaran las biblioteca:
    
    from scipy.special import legendre
    import matplotlib.pyplot as plt
    import numpy as np

    def gaussxw(N):
        x, w = np.polynomial.legendre.leggauss(N)
        return x, w 

    def gaussxwab(a, b, x, w):
        return 0.5 * (b - a) * x + 0.5 * (b + a), 0.5 * (b - a) * w

    def func(x):
        return np.sin(x**2)

    def suma(f,x,w):
        return np.sum(w * f(x))

    ##En N=15 la integral empieza a ser más exacta
    
    #main
    x15,w15 = gaussxw(15)
    x15,w15 = gaussxwab(0, np.pi, x15, w15)
    print(suma(func, x15, w15))

    El resultado es: 0.7726517126921726
