# Spacetime Absorption Theory — v2 Package

**DOI:** [10.5281/zenodo.25009909](https://doi.org/10.5281/zenodo.25009909)  
**Repository:** https://github.com/Cesart-0r/teoria-absorcion-espaciotiempo  
**Simulator:** https://cesart-0r.github.io/teoria-absorcion-espaciotiempo/simulador/

**Author of the theory:** César Ortega  
**Version:** 2.0.1  
**Date:** 2026-12-09

**Spanish version:** [README.md](README.md) · [tesis-v2.md](tesis-v2.md)

## Central idea

Mass absorbs space, and that absorption generates an inward flow. The v2 formulation expresses this with a compressible spatial density \(\sigma\) whose sink is localized in matter:

\[
\frac{\partial\sigma}{\partial t}
+\nabla\cdot(\sigma\mathbf v_{\text{flow}})
=-\kappa\rho_m,
\qquad \kappa>0.
\]

The closure law that fixes the speed of the flow is

\[
\mathbf g=-\nabla\Phi,
\qquad
u=\sqrt{-2\Phi},
\qquad
\mathbf v_{\text{flow}}=u\,\frac{\mathbf g}{|\mathbf g|}.
\]

For a uniform sphere, the flow reproduces Newtonian gravity outside and inside the body, with maximum acceleration

\[
a_{\max}=\frac{GM}{R^2}
\]

at the surface.

## Package contents

- `thesis-v2.en.md` — complete formulation, derivations, limits, and open questions (English).
- `tesis-v2.md` — complete formulation, derivations, limits, and open questions (Spanish).
- `README.en.md` — this file (English).
- `README.md` — package overview (Spanish).
- `simulador/index.html` — self-contained interactive simulator. Open it in a browser.
- `informe-validacion.md` — design and results of the numerical validation.
- `validacion.py` — reproducible validation script (Python 3 standard library only).
- `resultados-validacion.txt` — recorded output of the script.
- `CHANGELOG.md` — corrections in v2 relative to v1.
- `CITATION.cff` — citation metadata.
- `NOTA-AUTORIA.md` — authorship and assistance.
- `LICENSE` — MIT license for the code.
- `LICENSE-CC-BY-4.0.md` — CC BY 4.0 license for the thesis and documentation.

## Main test

The most effective simulation test included is the **grazing-pass sweep with transit through a uniform sphere** (\(G=1\), \(M=100\), \(R=2\), \(\kappa=0.01\), no smoothing, \(\varepsilon=0\)). It checks, all at once:

- exterior and interior trajectory against the analytical solution;
- \(a_{\max}=GM/R^2\) with no artificial caps;
- conservation of energy and angular momentum;
- convergence as \(\Delta t\) is reduced;
- constant absorption flux \(Q(r)=\kappa M\) outside the body;
- interior oscillation period \(2\pi\sqrt{R^3/(GM)}\).

The three-body mode is exploratory and uses explicit geometric regularization \(\varepsilon=0.05\); it is not the ratification test.

## Running the validation

```bash
python3 validacion.py
```

The script prints the tables and exits with code 0 only if all criteria are met.

## Status and limits

This is a **phenomenological theory** that reproduces Newtonian gravity in spherical symmetry. The simulation validates its internal and numerical consistency; by itself, it does not demonstrate the physical existence of \(\sigma\). Still open are the value and observable coupling of \(\kappa\) and \(\sigma\), the destination of the absorbed space, complete conservation during absorption, the treatment of \(\sigma\) in \(N\) bodies, and a possible relativistic extension.

## License

Dual license: **CC BY 4.0** for the thesis and documentation (`LICENSE-CC-BY-4.0.md`) and **MIT** for the code (`LICENSE`).
