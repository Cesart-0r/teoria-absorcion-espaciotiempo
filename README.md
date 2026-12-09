# Teoría de la Absorción del Espacio-Tiempo — Paquete v2

**English version:** [README.en.md](README.en.md) · [thesis-v2.en.md](thesis-v2.en.md)

**DOI:** [10.5281/zenodo.25009909](https://doi.org/10.5281/zenodo.25009909)  
**Repositorio:** https://github.com/Cesart-0r/teoria-absorcion-espaciotiempo  
**Simulador:** https://cesart-0r.github.io/teoria-absorcion-espaciotiempo/simulador/

**Autor de la teoría:** César Ortega  
**Versión:** 2.0.1  
**Fecha:** 2026-12-09

## Idea central

La masa absorbe espacio y esa absorción genera un flujo entrante. La formulación v2 lo expresa con una densidad espacial compresible \(\sigma\) cuyo sumidero está localizado en la materia:

\[
\frac{\partial\sigma}{\partial t}
+\nabla\cdot(\sigma\mathbf v_{\text{flujo}})
=-\kappa\rho_m,
\qquad \kappa>0.
\]

La ley de cierre que fija la rapidez del flujo es

\[
\mathbf g=-\nabla\Phi,
\qquad
u=\sqrt{-2\Phi},
\qquad
\mathbf v_{\text{flujo}}=u\,\frac{\mathbf g}{|\mathbf g|}.
\]

Para una esfera uniforme, el flujo reproduce la gravedad newtoniana fuera y dentro del cuerpo, con aceleración máxima

\[
a_{\max}=\frac{GM}{R^2}
\]

en la superficie.

## Contenido del paquete

- `tesis-v2.md` — formulación completa, derivaciones, límites y preguntas abiertas.
- `simulador/index.html` — simulador interactivo autocontenido. Ábrelo en un navegador.
- `informe-validacion.md` — diseño y resultados de la validación numérica.
- `validacion.py` — script reproducible de validación (solo biblioteca estándar de Python 3).
- `resultados-validacion.txt` — salida registrada del script.
- `CHANGELOG.md` — correcciones de la v2 respecto a la v1.
- `CITATION.cff` — metadatos de citación.
- `NOTA-AUTORIA.md` — autoría y asistencia.
- `LICENSE` — licencia MIT para el código.
- `LICENSE-CC-BY-4.0.md` — licencia CC BY 4.0 para la tesis y la documentación.

## Prueba principal

La prueba de simulación más efectiva incluida es el **barrido de rasantes con tránsito por una esfera uniforme** (\(G=1\), \(M=100\), \(R=2\), \(\kappa=0.01\), sin suavizado, \(\varepsilon=0\)). Comprueba a la vez:

- trayectoria exterior e interior frente a la solución analítica;
- \(a_{\max}=GM/R^2\) sin topes artificiales;
- conservación de energía y momento angular;
- convergencia al reducir \(\Delta t\);
- flujo de absorción constante \(Q(r)=\kappa M\) fuera del cuerpo;
- periodo de oscilación interior \(2\pi\sqrt{R^3/(GM)}\).

El modo de tres cuerpos es exploratorio y usa regularización geométrica explícita \(\varepsilon=0.05\); no es la prueba de ratificación.

## Ejecutar la validación

```bash
python3 validacion.py
```

El script imprime las tablas y termina con código de salida 0 solo si todos los criterios se cumplen.

## Estado y límites

Es una **teoría fenomenológica** que reproduce la gravedad newtoniana en simetría esférica. La simulación valida su consistencia interna y numérica; no demuestra por sí sola la existencia física de \(\sigma\). Quedan abiertos el valor y acoplamiento observable de \(\kappa\) y \(\sigma\), el destino del espacio absorbido, la conservación completa en la absorción, el tratamiento de \(\sigma\) en \(N\) cuerpos y una posible extensión relativista.

## Licencia

Licencia dual: **CC BY 4.0** para la tesis y la documentación (`LICENSE-CC-BY-4.0.md`) y **MIT** para el código (`LICENSE`).
