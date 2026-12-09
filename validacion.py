#!/usr/bin/env python3
"""Validación reproducible de la Teoría de la Absorción v2.

Prueba principal: barrido de rasantes con tránsito por una esfera uniforme.
Sin suavizado (epsilon=0), integrador Velocity-Verlet.
Solo biblioteca estándar.
"""
import math
import sys

G, M, R, KAPPA = 1.0, 100.0, 2.0, 0.01
SIGMA_R = KAPPA * math.sqrt(M) / (4 * math.pi * math.sqrt(2 * G) * R**1.5)


def phi(x, y):
    r = math.hypot(x, y)
    return -G * M / r if r >= R else -(G * M / (2 * R)) * (3 - r * r / (R * R))


def accel(x, y):
    r = math.hypot(x, y)
    s = -G * M / r**3 if r >= R else -G * M / R**3
    return s * x, s * y


def sigma(r):
    if r >= R:
        return SIGMA_R * (R / r) ** 1.5
    return SIGMA_R * (r / R) * math.sqrt(2 * R * R / (3 * R * R - r * r))


def flow_speed_r(r):
    if r >= R:
        return math.sqrt(2 * G * M / r)
    return math.sqrt(G * M / R**3 * (3 * R * R - r * r))


def absorption_flux(r):
    return 4 * math.pi * r * r * sigma(r) * flow_speed_r(r)


def run_grazing(b, v=5.0, dt=0.0005):
    x, y, vx, vy, t = -18.0, b, v, 0.0, 0.0
    ax, ay = accel(x, y)
    e0 = 0.5 * v * v + phi(x, y)
    l0 = -b * v
    dmin, amax, max_edrift = math.inf, 0.0, 0.0
    while t < 20:
        x += vx * dt + 0.5 * ax * dt * dt
        y += vy * dt + 0.5 * ay * dt * dt
        ax2, ay2 = accel(x, y)
        vx += 0.5 * (ax + ax2) * dt
        vy += 0.5 * (ay + ay2) * dt
        ax, ay = ax2, ay2
        t += dt
        r = math.hypot(x, y)
        dmin = min(dmin, r)
        amax = max(amax, math.hypot(ax, ay))
        energy = 0.5 * (vx * vx + vy * vy) + phi(x, y)
        max_edrift = max(max_edrift, abs((energy - e0) / e0))
        if r > 20 and x * vx + y * vy > 0:
            break
    ang_mom = x * vy - y * vx
    return {
        "b": b,
        "dmin": dmin,
        "amax": amax,
        "deflection": abs(math.degrees(math.atan2(vy, vx))),
        "max_edrift": max_edrift,
        "ldrift": abs((ang_mom - l0) / l0),
    }


def interior_period(dt=0.0005):
    x, y, vx, vy, t, prev = 1.8, 0.0, 0.0, 0.0, 0.0, 1.8
    ax, ay = accel(x, y)
    crossings = []
    while t < 5 and len(crossings) < 2:
        x += vx * dt + 0.5 * ax * dt * dt
        y += vy * dt + 0.5 * ay * dt * dt
        ax2, ay2 = accel(x, y)
        vx += 0.5 * (ax + ax2) * dt
        vy += 0.5 * (ay + ay2) * dt
        ax, ay = ax2, ay2
        t += dt
        if prev > 0 and x <= 0:
            crossings.append(t)
        prev = x
    # Dos cruces descendentes consecutivos distan un periodo completo.
    return crossings[1] - crossings[0]


def main():
    print("Validación v2 — barrido de rasantes (G=1, M=100, R=2, kappa=0.01, epsilon=0)")
    print("\nb    dmin      desviación  amax_muestreada  máx|dE/E0|    |dL/L0|")
    sweep = [run_grazing(b) for b in (1, 2, 3, 4, 4.5, 5)]
    for r in sweep:
        print(f"{r['b']:<4} {r['dmin']:<9.6f} {r['deflection']:<11.4f} "
              f"{r['amax']:<16.6f} {r['max_edrift']:<13.3e} {r['ldrift']:.3e}")

    print("\nConvergencia b=3")
    print("dt       dmin        desviación  máx|dE/E0|")
    conv = []
    for dt in (0.004, 0.002, 0.001, 0.0005):
        r = run_grazing(3, dt=dt)
        conv.append(r)
        print(f"{dt:<8} {r['dmin']:<11.6f} {r['deflection']:<11.4f} {r['max_edrift']:.3e}")

    qs = [absorption_flux(r) for r in (2, 3, 5, 10)]
    q_var = (max(qs) - min(qs)) / (KAPPA * M)
    period = interior_period()
    period_theory = 2 * math.pi * math.sqrt(R**3 / (G * M))
    transit = sweep[2]

    checks = [
        ("Q(r)=kappa*M constante fuera (r=2,3,5,10)", q_var < 1e-12,
         f"variación relativa={q_var:.3e}, Q={qs[0]:.6f}"),
        ("Convergencia dmin dt 0.001->0.0005", abs(conv[2]['dmin'] - conv[3]['dmin']) < 1e-4,
         f"delta={abs(conv[2]['dmin'] - conv[3]['dmin']):.3e}"),
        ("Energía con dt=0.001", conv[2]['max_edrift'] < 5e-5,
         f"máx|dE/E0|={conv[2]['max_edrift']:.3e}"),
        ("Tránsito b=3: amax≈GM/R^2 sin superarlo",
         24.9 < transit['amax'] <= G * M / R**2 + 1e-9,
         f"amax muestreada={transit['amax']:.6f}, teórica={G * M / R**2:.6f}"),
        ("Periodo interior=2pi*sqrt(R^3/(GM))",
         abs(period - period_theory) / period_theory < 2e-3,
         f"medido={period:.6f}, teórico={period_theory:.6f}"),
    ]
    print("\nCriterios")
    ok = True
    for name, passed, detail in checks:
        ok = ok and passed
        print(f"{'✓' if passed else '✗'} {name} ({detail})")
    print("\nResultado:", "VALIDACIÓN SUPERADA" if ok else "VALIDACIÓN NO SUPERADA")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
