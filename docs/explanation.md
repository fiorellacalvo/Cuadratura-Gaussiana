#Explicación

En el programa se va a realizar el cálculo de integrales bajo el método de Cuadratura Gaussiana.

La Cuadratura Gaussiana es una forma para valuar integrales, se inicia por:
\begin{align}
\int_a^b f(x) {\rm{d}}x \approx \sum_{k=1}^N w_k f(x_k)
\end{align}
$w_k$ son los pesos y $x_k$ son los puntos de muestreo

* Este método funciona cuando los puntos de muestreo no se encuentran en a una misma distancia 
* El valor es exacto para un polinomio de grado $(2N-1)$

## Polinomios de Legendre

Los polinomios de Legendre son un sistema de polinomios ortogonales que pueden ser definidos de manera recursiva. Tenemos:
\begin{align}
\forall (M, N) \in\mathbb N^2, \quad \int_{-1}^1 {\rm{d}}x P_N(x)P_M(x) = \frac{2\delta_{MN}}{2N+1}.
\end{align}
Se debe de observar que el polinomio está definido en un intervalo de [-1,1]

Para calcular $w_k$ y $x_k$:

* $x_k$ corresponden a las $N$ raíces (ceros) de los polinomios de Legendre $P_N(x)$ de orden $N$.
* Los pesos se eligen tal que:
 - $\displaystyle w_k = \left[\frac{2}{1-x^2}\left(\frac{dP_N}{dx}\right)^{-2}\right]_{x={x_k}}$, con $x_k$ que cumple $P_N(x_k)=0$

Para evaluar la integral en distintos intervalos de integración, se necesita, primero, evaluar $w_k$ y $x_k$ con el intervalo de $[-1,1]$. Luego, se pueden escalar los parámetros para ser escalados en un intervalo $[a,b]$
