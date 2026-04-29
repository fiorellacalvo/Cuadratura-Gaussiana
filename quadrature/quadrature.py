#!/usr/bin/env python3

from scipy.special import legendre
import numpy as np

def gaussxw(N):
    """Calcula y retorna los pesos y puntos de muestreo para un intervalo [-1,1]

    Examples:
        >>> gausswx(2)
        [-0.57735027 0.57735027] [1. 1.]

    Args:
        N (int): Número de grado del polinomio de legendre.

    Returns:
        x: representa los puntos de muestreo.
        w: representa los pesos.

    """
    x, w = np.polynomial.legendre.leggauss(N)
    return x, w

def gaussxwab(a, b, x, w):
    """ Calcula y retorna los pesos y puntos de muestreo nuevos según el intervalo [a,b]
    
    Examples:
        >>> gaussxwab(0, np.pi, [-0.57735027 0.57735027], [1. 1.])
        [0.66389664 2.47769601] [1.57079633 1.57079633]
    
    Args:
        a: representa el limite inferior de la integral.
        b: representa el limite superior de la integral.
        x: representa los puntos de muestreo calculados en la función 'gaussxw(N)'.
        w: representa los pesos calculados en la función 'gaussxw(N)'.

    Returns:
        Los nuevos pesos y puntos de muestreo, obtenido de la pagina 168 del libro de Newman.

    """
    return 0.5 * (b - a) * x + 0.5 * (b + a), 0.5 * (b - a) * w

def func(x):
    """función a integrar (sin(x²))
    
    Examples:
        >>> func(np.pi)
        0
        >>> func(np.pi/2)
        0,624266

    Args:
        x: representa la variable independiente de la función.

    Returns:
        La función de seno de una variable independiente elevada al cuadrado.
    """
    return np.sin(x**2) 

def suma(f, x, w):
    """Sumatoria de la Cuadrantura Gaussiana
    
    Examples:
        >>> suma(func, [0.66389664 2.47769601], [1.57079633 1.57079633]) 
        0.4444055098839264

    Args:
        f: representa la función a integrar.
        x: representa los puntos de muestreo.
        w: representa los pesos.
    
    Returns:
        Sumatoria de la multiplicación de los pesos for la función evaluada en los puntos de muestreo. 

    """
    return np.sum(w*f(x))
