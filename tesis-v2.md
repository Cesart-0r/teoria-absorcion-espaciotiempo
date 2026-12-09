# Teoría de la Absorción del Espacio-Tiempo

## Reformulación rigurosa (v2): la masa absorbe espacio y genera el flujo

**Autor de la teoría:** César Ortega  
**Versión:** 2.0.0  
**Fecha:** 2026-12-09

**Estado del documento:** propuesta fenomenológica basada en el postulado original de absorción. No es una teoría establecida ni un sustituto demostrado de la relatividad general.

**Consenso:** el 2026-12-09, Gemini aceptó esta formulación v2 en la conversación original del proyecto, con el matiz terminológico de llamar «regularización geométrica» al término de suavizado del simulador y «cota del código» a \(2GM/R^2\), distinta del \(a_{\max}=GM/R^2\) teórico de la esfera uniforme.

---

## 1. Resumen honesto

El principio original se mantiene como fundamento de la teoría: **la masa absorbe espacio, esa absorción actúa como sumidero y genera un flujo entrante**. Para formularlo de forma matemáticamente consistente, el espacio absorbido se describe con una densidad espacial compresible \(\sigma(\mathbf x,t)\) que se mueve con velocidad \(\mathbf v_{\text{flujo}}\). La materia es el sumidero de \(\sigma\); fuera de la materia no hay absorción.

Con una ley de cierre adicional para la rapidez del flujo —la velocidad local de escape asociada al potencial—, para un cuerpo esférico la aceleración material del flujo estacionario reproduce exactamente la gravedad newtoniana, tanto fuera como dentro de una esfera uniforme. La aceleración es finita para un cuerpo extenso y alcanza su máximo en la superficie.

La reformulación corrige tres afirmaciones de la versión anterior, sin abandonar el mecanismo de absorción:

1. La absorción no se escribe como \(\nabla\cdot\mathbf v=-8\pi G\rho\), sino como un sumidero en la continuidad de la densidad espacial: \(\partial_t\sigma+\nabla\cdot(\sigma\mathbf v_{\text{flujo}})=-\kappa\rho_m\).
2. La aceleración máxima no es \(2GM/R^2\), sino \(GM/R^2\) para una esfera uniforme.
3. El modelo no se presenta como equivalente a la relatividad general ni como eliminación demostrada de sus singularidades.

También distingue con claridad entre:

- el **mecanismo postulado**: absorción de espacio por la masa y flujo entrante generado por ese sumidero;
- la **ley de cierre**: la relación que fija la rapidez del flujo, necesaria porque la continuidad por sí sola no la determina;
- la **regularización numérica** del simulador (suavizado \(\varepsilon\)), que no debe presentarse como un efecto físico salvo que se postule y se contraste como tal.

---

## 2. Cómo puede la absorción generar el flujo sin contradecir a Newton

Sea \(\sigma(\mathbf x,t)\) la densidad del espacio absorbible y \(\rho_m(\mathbf x,t)\) la densidad de materia. El postulado de absorción se escribe como una ecuación de continuidad con sumidero solo donde hay masa:

\[
\frac{\partial\sigma}{\partial t}
+\nabla\cdot(\sigma\mathbf v_{\text{flujo}})
=-\kappa\rho_m,
\qquad \kappa>0.
\]

Aquí \(\kappa\) es una constante de absorción por determinar. Si \(\sigma\) tiene unidades de densidad de masa, \(\kappa\) tiene unidades de \(1/\text{tiempo}\) y la masa total absorbe espacio a ritmo \(Q=\kappa M\). Fuera de la materia, \(\rho_m=0\) y no hay absorción: el flujo espacial se conserva al atravesar esferas exteriores.

### 2.1 El espacio absorbido debe ser compresible

En régimen estacionario y simetría esférica, fuera del cuerpo,

\[
\nabla\cdot(\sigma\mathbf v_{\text{flujo}})=0
\quad\Longrightarrow\quad
r^2\sigma(r)u(r)=\text{constante},
\]

donde \(u=|\mathbf v_{\text{flujo}}|\) es la rapidez entrante.

Si el espacio fuese incompresible (\(\sigma=\text{constante}\)), se obtendría \(u\propto1/r^2\) y la aceleración material del flujo sería proporcional a \(1/r^5\), no a \(1/r^2\). Esa fue la incompatibilidad de la formulación anterior.

En cambio, con la ley de cierre de la sección 3,

\[
u(r)=\sqrt{\frac{2GM}{r}}\qquad(r\ge R),
\]

la continuidad da una densidad espacial compresible

\[
\boxed{\sigma(r)=\sigma_R\left(\frac{R}{r}\right)^{3/2}}\qquad(r\ge R),
\]

donde \(\sigma_R\) es su valor en la superficie. El flujo total de espacio que entra en el cuerpo es constante a través de cualquier esfera exterior:

\[
Q=4\pi R^2\sigma_R\sqrt{\frac{2GM}{R}}=\kappa M,
\]

de donde

\[
\sigma_R=\frac{\kappa\sqrt{M}}{4\pi\sqrt{2G}\,R^{3/2}}.
\]

Punto clave: aunque \(\nabla\cdot\mathbf v_{\text{flujo}}\neq0\) fuera del cuerpo, eso **no** significa que haya absorción en el vacío. La absorción es la divergencia del flujo de densidad espacial, \(\nabla\cdot(\sigma\mathbf v_{\text{flujo}})\), y esa sí es cero fuera de la masa porque \(\sigma\) varía con \(r\).

### 2.2 Absorción dentro de una esfera uniforme

Dentro de una esfera uniforme, \(\rho_m\) es constante y la absorción por unidad de volumen es \(S_{\text{abs}}=\kappa\rho_m\), también constante. Con la rapidez interior de la sección 4, la continuidad estacionaria da

\[
\boxed{
\sigma_{\text{int}}(r)
=\sigma_R\,\frac{r}{R}\,
\sqrt{\frac{2R^2}{3R^2-r^2}}
}\qquad(0\le r\le R),
\]

que vale \(\sigma_R\) en la superficie y tiende a cero en el centro: el interior está empobrecido en densidad espacial por la absorción distribuida en la masa. Nótese que \(\sigma_{\text{int}}\) es proporcional a \(r/R\), no a \((r/R)^2\). En efecto, con la componente radial entrante \(v_r=-u_{\text{int}}\),

\[
r^2\sigma_{\text{int}}u_{\text{int}}
=\sigma_R\sqrt{\frac{2GM}{R}}\,\frac{r^3}{R},
\qquad
\nabla\cdot(\sigma_{\text{int}}\mathbf v_{\text{flujo}})
=-\frac{1}{r^2}\frac{d}{dr}\left(r^2\sigma_{\text{int}}u_{\text{int}}\right)
=-\frac{3\sigma_R}{R}\sqrt{\frac{2GM}{R}}
=-\kappa\rho_m,
\]

donde la última igualdad usa la definición de \(\sigma_R\) de la sección 2.1 y \(\rho_m=3M/(4\pi R^3)\). El total absorbido en el volumen, \(\kappa\rho_m\cdot\frac43\pi R^3=\kappa M\), coincide con el flujo que entra por la superficie.

### 2.3 Qué falta para que sea una teoría completa

La continuidad con sumidero establece el mecanismo —la masa absorbe espacio y el espacio fluye hacia ella—, pero por sí sola no fija la rapidez \(u(r)\): es una ecuación para dos campos, \(\sigma\) y \(\mathbf v_{\text{flujo}}\). Hace falta la ley de cierre de la sección 3.

Quedan además preguntas abiertas que la v2 declara en vez de ocultar: el valor y las unidades observables de \(\kappa\) y \(\sigma\); adónde va el espacio absorbido y cómo se conservan energía y momento en ese proceso; cómo se superponen los flujos de varias masas; y el hecho de que el perfil exterior anterior da \(\sigma\to0\) en el infinito, sin densidad espacial de fondo. Hasta que \(\sigma\) tenga un acoplamiento observable independiente, el sector de absorción es el mecanismo postulado de la teoría, pero todavía no una predicción contrastada por separado de la gravedad newtoniana.

---

## 3. Postulados de la v2

### P1. La masa absorbe espacio y genera el flujo

La materia absorbe densidad espacial \(\sigma\) según

\[
\frac{\partial\sigma}{\partial t}
+\nabla\cdot(\sigma\mathbf v_{\text{flujo}})
=-\kappa\rho_m,
\qquad \kappa>0.
\]

El sumidero está localizado en la masa. Esa absorción es la que genera el comportamiento de flujo entrante del espacio hacia el cuerpo.

### P2. Dinámica newtoniana por potencial (ley de cierre)

En el dominio no relativista existe un potencial gravitatorio \(\Phi(\mathbf x,t)\), normalizado con \(\Phi\to0\) en el infinito, y la aceleración de una partícula de prueba es

\[
\mathbf g=-\nabla\Phi,
\qquad
\ddot{\mathbf x}=\mathbf g(\mathbf x,t).
\]

Las partículas **no** se mueven con la velocidad del flujo: \(\dot{\mathbf x}\neq\mathbf v_{\text{flujo}}\) en general. Si lo hicieran, solo describirían caída radial y no órbitas.

### P3. Campo de flujo generado

Donde \(\Phi<0\) y \(\mathbf g\neq\mathbf 0\), se define

\[
u(\mathbf x)=\sqrt{-2\Phi(\mathbf x)},
\qquad
\mathbf v_{\text{flujo}}(\mathbf x)
=u(\mathbf x)\,\frac{\mathbf g(\mathbf x)}{|\mathbf g(\mathbf x)|}.
\]

La rapidez \(u\) es la velocidad local de escape asociada al potencial. La dirección es la de la aceleración gravitatoria.

Esta relación es la **ley de cierre** de la teoría: junto con el sumidero de absorción de P1, determina el perfil del flujo generado. La continuidad por sí sola no fija la rapidez; sin una ley de cierre, infinitos pares \((\sigma,\mathbf v_{\text{flujo}})\) cumplirían la absorción localizada.

### P4. Cuerpos extensos antes que masas puntuales

Un cuerpo físico tiene radio \(R>0\) y una distribución de densidad. La masa puntual es una idealización límite \(R\to0\), en la que la singularidad newtoniana reaparece. La finitud de la aceleración procede de la extensión del cuerpo, no de un tope añadido a mano.

### P5. Regularización explícita, solo si se usa

Para encuentros muy próximos entre partículas puntuales puede introducirse una longitud de regularización \(\ell\) o \(\varepsilon\). Hay dos usos que no deben mezclarse:

- **Numérico:** \(\varepsilon\) es suavizado computacional. Los resultados físicos deben mostrar convergencia al reducir \(\varepsilon\) y el paso temporal.
- **Físico:** \(\ell\) es un parámetro nuevo de una gravedad newtoniana modificada. Entonces hay que proponer su valor o su ley de escala y contrastar sus predicciones.

La v2 no fija todavía ningún valor físico de \(\ell\); por tanto, en su forma básica no hace predicciones nuevas fuera de un cuerpo esférico.

---

## 4. Un cuerpo esférico uniforme

Sea una esfera de masa \(M\), radio \(R\) y densidad constante.

### 4.1 Exterior (\(r\ge R\))

\[
\Phi_{\text{ext}}(r)=-\frac{GM}{r},
\qquad
\mathbf v_{\text{flujo}}(r)=-\sqrt{\frac{2GM}{r}}\,\hat{\mathbf r}.
\]

La aceleración material del flujo estacionario es

\[
(\mathbf v_{\text{flujo}}\cdot\nabla)\mathbf v_{\text{flujo}}
=v_r\frac{dv_r}{dr}\,\hat{\mathbf r}
=-\frac{GM}{r^2}\,\hat{\mathbf r}
=\mathbf g.
\]

### 4.2 Interior (\(0<r\le R\))

El potencial newtoniano interior es

\[
\Phi_{\text{int}}(r)
=-\frac{GM}{2R}\left(3-\frac{r^2}{R^2}\right).
\]

Por P3, la rapidez del flujo es

\[
u_{\text{int}}(r)
=\sqrt{\frac{GM}{R^3}\left(3R^2-r^2\right)},
\qquad
\mathbf v_{\text{flujo}}=-u_{\text{int}}(r)\,\hat{\mathbf r}.
\]

Su aceleración material reproduce la gravedad interior estándar:

\[
(\mathbf v_{\text{flujo}}\cdot\nabla)\mathbf v_{\text{flujo}}
=-\frac{GMr}{R^3}\,\hat{\mathbf r}
=\mathbf g.
\]

### 4.3 Continuidad y máximo

En \(r=R\) coinciden el potencial, la rapidez del flujo y la aceleración de ambos lados:

\[
u(R)=\sqrt{\frac{2GM}{R}},
\qquad
\mathbf g(R)=-\frac{GM}{R^2}\,\hat{\mathbf r}.
\]

Por tanto, la aceleración máxima en magnitud para esta esfera uniforme es

\[
\boxed{a_{\max}=\frac{GM}{R^2}}
\]

y se alcanza en la superficie. En el centro, \(\mathbf g=\mathbf 0\). La rapidez del flujo tiende a \(\sqrt{3GM/R}\) cuando \(r\to0^+\), pero su dirección radial no está definida en el punto exacto \(r=0\); el campo de flujo se define para \(r>0\); la absorción, en cambio, está distribuida en todo el volumen de la masa según P1, no concentrada en el centro. La dinámica, gobernada por \(\mathbf g\), sí está bien definida en el centro.

### 4.4 Divergencia

Fuera del cuerpo,

\[
\nabla\cdot\mathbf v_{\text{flujo}}
=-\frac{3}{2}\sqrt{\frac{2GM}{r^3}}.
\]

Dentro,

\[
\nabla\cdot\mathbf v_{\text{flujo}}
=
\frac{3\sqrt{GM}\,(r^2-2R^2)}
{R^{3/2}\,r\,\sqrt{3R^2-r^2}},
\qquad 0<r\le R.
\]

La divergencia de la velocidad no es cero porque el espacio absorbido es compresible. La absorción propiamente dicha es \(-\nabla\cdot(\sigma\mathbf v_{\text{flujo}})=\kappa\rho_m\): cero fuera de la masa y positiva dentro de ella, como se derivó en la sección 2.

---

## 5. Regularización de una masa puntual

Si, como modificación fenomenológica o como regularización numérica, se usa el potencial de Plummer

\[
\Phi_\ell(r)=-\frac{GM}{\sqrt{r^2+\ell^2}},
\]

entonces

\[
\mathbf g_\ell(\mathbf r)
=-\frac{GM\,\mathbf r}{(r^2+\ell^2)^{3/2}},
\qquad
u_\ell(r)=\frac{\sqrt{2GM}}{(r^2+\ell^2)^{1/4}}.
\]

La aceleración es finita, se anula en el centro y alcanza su máximo en \(r=\ell/\sqrt2\):

\[
\boxed{a_{\max}=\frac{2}{3\sqrt3}\frac{GM}{\ell^2}}
\approx0{,}385\,\frac{GM}{\ell^2}.
\]

La desviación respecto a Newton es

\[
\frac{|\mathbf g_\ell|}{GM/r^2}
=\left[1+\left(\frac{\ell}{r}\right)^2\right]^{-3/2}.
\]

Consecuencias:

- Si \(\ell\) es numérico, debe declararse y estudiarse la convergencia \(\ell\to0\).
- Si \(\ell\) es físico, esta fórmula es una predicción contrastable.
- Tomar \(\ell=R\) para un cuerpo esférico sólido produciría desviaciones enormes justo fuera de su superficie y no debe hacerse sin evidencia: el exterior de una esfera uniforme ya está descrito por el potencial de la sección 4.

Una posible línea futura sería postular una ley de escala para \(\ell\), por ejemplo proporcional al radio de Schwarzschild, \(\ell=\alpha\,2GM/c^2\), con \(\alpha\) adimensional por restringir experimentalmente. La v2 **no** adopta esa ley; queda como pregunta abierta.

---

## 6. Sistema de \(N\) cuerpos

Para partículas con regularización simétrica \(\varepsilon_{ij}=\varepsilon_{ji}\), la energía potencial es

\[
U=-\sum_{i<j}
\frac{G m_i m_j}{\sqrt{|\mathbf x_i-\mathbf x_j|^2+\varepsilon_{ij}^2}}.
\]

La aceleración del cuerpo \(i\) es

\[
\mathbf a_i
=-\sum_{j\neq i}
G m_j\,
\frac{\mathbf x_i-\mathbf x_j}
{\left(|\mathbf x_i-\mathbf x_j|^2+\varepsilon_{ij}^2\right)^{3/2}}.
\]

Con \(\varepsilon_{ij}=\varepsilon_{ji}\), las fuerzas por pares cumplen la tercera ley de Newton. En el sistema continuo de ecuaciones diferenciales se conservan la energía total \(E=T+U\), el momento lineal y el momento angular.

El campo de flujo generado por la absorción conjunta se define, mediante la ley de cierre, desde

\[
\Phi(\mathbf x)
=-\sum_i\frac{G m_i}{\sqrt{|\mathbf x-\mathbf x_i|^2+\varepsilon_i^2}},
\qquad
u=\sqrt{-2\Phi},
\qquad
\mathbf v_{\text{flujo}}=u\,\frac{\mathbf g}{|\mathbf g|}.
\]

**Limitación importante:** con varios centros, en general

\[
(\mathbf v_{\text{flujo}}\cdot\nabla)\mathbf v_{\text{flujo}}\neq\mathbf g.
\]

La identidad exacta se ha demostrado aquí para simetría esférica. En \(N\) cuerpos, la dinámica de las partículas la gobierna el potencial y la absorción total es \(\kappa\sum_i\rho_i\); cómo se reparte \(\sigma\) entre varios sumideros es una cuestión abierta de la teoría (sección 10).

### Colisiones entre cuerpos (distintas de la absorción de espacio)

La absorción de espacio de P1 no incluye por sí sola colisión ni fusión entre cuerpos materiales. Si los radios \(R_i\) son físicos y \(|\mathbf x_i-\mathbf x_j|\le R_i+R_j\), el simulador debe aplicar una regla separada y declarada, por ejemplo:

- detener la simulación y marcar el impacto;
- rebote elástico;
- fusión conservando masa y momento lineal, registrando la energía cinética perdida.

Dejar que los cuerpos se atraviesen solo es válido si se declara que son partículas puntuales y los radios son meramente visuales.

---

## 7. Integración numérica y afirmaciones permitidas

El integrador recomendado es Velocity-Verlet:

\[
\mathbf x_i(t+\Delta t)
=\mathbf x_i(t)+\mathbf v_i(t)\Delta t
+\frac12\mathbf a_i(t)\Delta t^2,
\]

\[
\mathbf v_i(t+\Delta t)
=\mathbf v_i(t)
+\frac12\left[\mathbf a_i(t)+\mathbf a_i(t+\Delta t)\right]\Delta t.
\]

Es simpléctico y de segundo orden: el error de energía suele oscilar de forma acotada en integraciones adecuadas, pero **no** es cero ni garantiza una cota universal como \(10^{-14}\). La deriva debe calcularse de verdad,

\[
\frac{\Delta E}{E_0}=\frac{E(t)-E(0)}{|E(0)|},
\]

y publicarse junto con \(\Delta t\), \(\varepsilon_{ij}\), el número de subpasos y una prueba de convergencia reduciendo \(\Delta t\) y \(\varepsilon\).

Del mismo modo:

- «Caos de Lyapunov» solo debe afirmarse si se calcula un exponente finito de Lyapunov con un método declarado (vectores tangentes o trayectorias próximas renormalizadas).
- El HUD debe distinguir aceleración actual, aceleración máxima observada y cualquier tope teórico.
- Ningún botón debe anunciar conexión con una API o un fenómeno (Mercurio, NASA) si no está implementado.

### Prueba de regresión del paso rasante

Para el preset anterior (\(M=1200\), \(R=0{,}30\), asteroide desde \((-14,\,1{,}45)\) con velocidad \((28{,}5,\,0)\), en unidades del simulador y aproximando el centro como fijo):

- Newton puro: \(d_{\min}\approx0{,}61\), desviación \(\approx97^\circ\).
- Con suavizado \(\varepsilon=0{,}36\) en la fórmula antigua \(GM/(d^2+\varepsilon^2)\): \(d_{\min}\approx0{,}65\), desviación \(\approx81^\circ\).

Ese preset sirve para detectar el efecto del suavizado. No prueba la saturación, porque la aceleración máxima newtoniana del paso, \(\approx3209\), está muy por debajo de cualquier tope de la versión anterior.

---

## 8. Relación con la relatividad general

El flujo \(v=-\sqrt{2GM/r}\) recuerda al «río» de las coordenadas de Painlevé–Gullstrand para Schwarzschild. En esas coordenadas, la métrica puede escribirse (con \(c=1\)) como

\[
ds^2=-\left(1-\frac{2GM}{r}\right)dt^2
+2\sqrt{\frac{2GM}{r}}\,dt\,dr
+dr^2+r^2d\Omega^2.
\]

Adoptar esa métrica es adoptar la relatividad general en otra coordenada, no una teoría nueva. El factor de reloj estacionario \(\sqrt{1-2GM/(rc^2)}\) fuera del horizonte no basta para reclamar equivalencia completa.

La v2 se limita al dominio newtoniano: velocidades pequeñas frente a \(c\) y campo débil, \(|\Phi|\ll c^2\). No afirma nada demostrado sobre precesión de Mercurio, desviación de la luz, agujeros negros ni eliminación de la singularidad de curvatura. Una extensión relativista exigiría una métrica covariante, ecuaciones de campo, acoplamiento con la materia y predicciones para esos fenómenos.

---

## 9. Qué predice y qué no predice la v2

### Sí afirma

- Que la masa absorbe espacio según \(\partial_t\sigma+\nabla\cdot(\sigma\mathbf v_{\text{flujo}})=-\kappa\rho_m\), generando el flujo entrante, con absorción localizada en la materia y densidad espacial compresible.
- En simetría esférica, ese flujo reproduce exactamente la gravedad newtoniana exterior e interior de una esfera uniforme.
- Aceleración finita para cuerpos extensos, con máximo \(GM/R^2\) en la superficie de la esfera uniforme.
- Un esquema \(N\)-cuerpos conservativo en el continuo, con regularización explícita y comprobable.
- Si \(\ell\) se postula como físico, una desviación concreta de la ley de Newton dada por \(\left[1+(\ell/r)^2\right]^{-3/2}\).

### No afirma

- Que el espacio absorbido sea incompresible: con \(\sigma\) constante no se obtiene la ley de Newton.
- Que la gravedad se derive solo de la continuidad del sumidero: hace falta además la ley de cierre que fija la rapidez del flujo.
- Equivalencia con la relatividad general ni supresión de singularidades relativistas.
- Conservación numérica exacta de la energía ni caos medido sin cálculo explícito.

---

## 10. Preguntas abiertas

1. ¿Qué valores y acoplamientos observables tienen \(\kappa\) y \(\sigma\), adónde va el espacio absorbido y cómo se conservan energía y momento en la absorción?
2. ¿Debe \(\ell\) ser solo numérico o un parámetro físico? Si es físico, ¿cuál es su valor o ley de escala y qué datos lo restringen?
3. ¿Puede definirse un campo de flujo multicéntrico con una identidad dinámica exacta, sin caústicas ni ambigüedades en los puntos donde \(\mathbf g=\mathbf 0\)?
4. ¿Qué regla física de colisión/fusión debe acompañar a los radios finitos?
5. ¿Existe una extensión covariante que recupere la relatividad general en el límite adecuado y haga alguna predicción distinta contrastable?

Hasta responder a estas preguntas, la presentación correcta del proyecto es: **teoría fenomenológica de absorción de espacio que reproduce la gravedad newtoniana en simetría esférica**, no una teoría gravitatoria confirmada.
