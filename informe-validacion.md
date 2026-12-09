# Informe de validación — Simulador v2

**Fecha:** 2026-12-09  
**Versión:** 2.0.1

## Objetivo

Comprobar que la implementación de la Teoría de la Absorción v2 es internamente consistente y numéricamente convergente en su dominio de simetría esférica. Esta validación no pretende demostrar por sí sola la existencia física de la densidad espacial \(\sigma\).

## Diseño de la prueba

La prueba principal es un **barrido de rasantes con tránsito por una esfera uniforme**, elegida frente a tres cuerpos porque admite comparación analítica y ejercita simultáneamente el exterior, el interior, la aceleración máxima, la conservación y el flujo de absorción.

Parámetros: \(G=1\), \(M=100\), \(R=2\), \(\kappa=0.01\), velocidad inicial \(v=5\) desde \(x=-18\), sin suavizado (\(\varepsilon=0\)), integrador Velocity-Verlet.

Aceleración exacta por tramos:

\[
\mathbf a=
\begin{cases}
-GM\mathbf r/r^3, & r\ge R,\\
-GM\mathbf r/R^3, & r<R.
\end{cases}
\]

## Resultados reproducibles (`validacion.py`)

| b | dmin | desviación | a máx. muestreada | máx \|ΔE/E₀\| |
|---:|---:|---:|---:|---:|
| 1 | 0.392866 | 20.4323° | 24.997066 | 1.614e-05 |
| 2 | 0.800792 | 41.8521° | 24.981201 | 6.627e-06 |
| 3 | 1.247455 | 65.6211° | 24.992678 | 8.210e-06 |
| 4 | 1.797874 | 93.3500° | 24.996271 | 3.503e-06 |
| 4.5 | 2.190178 | 95.6392° | 20.846887 | 2.309e-06 |
| 5 | 2.630466 | 89.1124° | 14.452221 | 1.144e-06 |

Convergencia para \(b=3\): \(d_{\min}\) pasa de 1.247585 (\(\Delta t=0.004\)) a 1.247455 (\(\Delta t=0.0005\)); entre \(\Delta t=0.001\) y \(0.0005\) cambia solo \(9.001\times10^{-6}\).

Criterios superados:

- ✓ \(Q(r)=\kappa M\) constante fuera del cuerpo en \(r=2,3,5,10\): \(Q=1.000000\), variación relativa \(3.331\times10^{-16}\).
- ✓ Convergencia de \(d_{\min}\) al reducir \(\Delta t\).
- ✓ Deriva máxima de energía con \(\Delta t=0.001\): \(2.261\times10^{-5}\).
- ✓ En el tránsito \(b=3\), \(a_{\max}\) muestreada \(=24.992678\), sin superar el teórico \(GM/R^2=25\) y sin tope artificial en el código.
- ✓ Periodo interior medido \(1.777000\) frente al teórico \(2\pi\sqrt{R^3/(GM)}=1.777153\).

La salida completa registrada está en `resultados-validacion.txt`. Para reproducirla:

```bash
python3 validacion.py
```

## Validación dentro del simulador

El botón «Ejecutar validación completa» del simulador repite estas comprobaciones en el navegador y superó sus 8 criterios, incluidos la coincidencia de los rasantes exteriores con la periapsis y desviación keplerianas analíticas. El script `validacion.py` evalúa 5 criterios; `resultados-validacion.txt` está incluido en el paquete.

Nota de reproducibilidad: `validacion.py` integra los rasantes desde \(x=-18\) hasta \(r>20\), mientras que la validación interna del simulador integra desde \(x=-60\) hasta \(r>90\) para comparar con la asíntota kepleriana. La física y los parámetros son los mismos; difiere solo la ventana de integración.

## Interpretación

La simulación ratifica la consistencia interna y numérica de la v2: el mecanismo de absorción con \(\sigma\) compresible, la ley de cierre y la dinámica por tramos forman un modelo coherente que reproduce la gravedad newtoniana en simetría esférica. Una ratificación física de \(\sigma\) requeriría una predicción observable independiente.
