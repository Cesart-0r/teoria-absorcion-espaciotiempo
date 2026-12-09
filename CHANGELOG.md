# Registro de cambios

## 2.0.1 — 2026-12-09

- Corrección de autoría: el autor de la teoría es **César Ortega** (en la v2.0.0 se puso erróneamente «Mark»). Sin cambios en la formulación, el simulador ni la validación.

## 2.0.0 — 2026-12-09

Reformulación rigurosa consensuada de la teoría. El fundamento se mantiene: la masa absorbe espacio y esa absorción genera el flujo.

### Correcciones respecto a la v1

- La absorción se formula como sumidero de una densidad espacial compresible:
  \(\partial_t\sigma+\nabla\cdot(\sigma\mathbf v)=-\kappa\rho_m\),
  en lugar de \(\nabla\cdot\mathbf v=-8\pi G\rho\).
- Se añade la ley de cierre \(u=\sqrt{-2\Phi}\), necesaria porque la continuidad por sí sola no fija la rapidez del flujo.
- La aceleración máxima de una esfera uniforme se corrige a \(a_{\max}=GM/R^2\). El valor \(2GM/R^2\) queda solo como cota arbitraria del código anterior, no como resultado teórico.
- El interior de la esfera usa el potencial y la rapidez consistentes, con aceleración \(-GMr/R^3\) hacia el centro.
- Se retira la afirmación de que el teorema de Kelvin garantiza \(\Delta E/E_0<10^{-14}\): la deriva energética se mide.
- Se retira la afirmación de equivalencia demostrada con la relatividad general.
- El simulador principal usa la aceleración exacta por tramos sin suavizado (\(\varepsilon=0\)) y Velocity-Verlet real.
- La regularización en tres cuerpos se declara explícitamente (\(\varepsilon=0.05\)) y ese modo se presenta como exploratorio.
- Se eliminan los botones y afirmaciones no implementados de la versión anterior.

### Validación

- Barrido de rasantes con tránsito interior, convergencia en \(\Delta t\), conservación, \(Q=\kappa M\), \(a_{\max}\) y periodo interior: ver `informe-validacion.md` y `validacion.py`.
