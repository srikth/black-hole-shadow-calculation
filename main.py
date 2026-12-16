
import numpy as np
import matplotlib.pyplot as plt


def photon_orbit_radii(a):
    """Equatorial prograde / retrograde photon-orbit radii (the r-range limits)."""
    r_pro = 2 * (1 + np.cos((2 / 3) * np.arccos(-a)))
    r_ret = 2 * (1 + np.cos((2 / 3) * np.arccos(a)))
    return r_pro, r_ret


def impact_parameters(r, a):
    xi = -(r**3 - 3 * r**2 + a**2 * r + a**2) / (a * (r - 1))
    eta = r**3 * (4 * a**2 - r * (r - 3) ** 2) / (a**2 * (r - 1) ** 2)
    return xi, eta


def shadow_curve(a, theta0_deg, n=20000):
    """Return (alpha, beta_upper) for the shadow edge; beta_lower = -beta_upper."""
    th = np.radians(theta0_deg)
    r_pro, r_ret = photon_orbit_radii(a)
    r = np.linspace(r_pro, r_ret, n)
    xi, eta = impact_parameters(r, a)
    alpha = -xi / np.sin(th)
    beta2 = eta + a**2 * np.cos(th) ** 2 - xi**2 / np.tan(th) ** 2 if th != np.pi / 2 \
        else eta + a**2 * np.cos(th) ** 2
    ok = beta2 >= 0
    return alpha[ok], np.sqrt(beta2[ok])


def run_checks():
    a = 0.001
    al, be = shadow_curve(a, 90.0)
    radius = np.hypot(al, be)
    print("Schwarzschild limit (a=0.001, edge-on)")
    print(f"  mean radius = {radius.mean():.4f}   expected 3*sqrt(3) = {3*np.sqrt(3):.4f}")
    al, be = shadow_curve(0.9999, 90.0)
    print("Extreme Kerr (a=0.9999, edge-on)")
    print(f"  alpha_min = {al.min():.3f} (expected ~ -2),  alpha_max = {al.max():.3f} (expected ~ 7)")


def make_plot():
    fig, ax = plt.subplots(1, 2, figsize=(12, 5.5))
    for a in (0.01, 0.5, 0.9, 0.998):
        al, be = shadow_curve(a, 90.0)
        line, = ax[0].plot(al, be, label=f"a = {a}")
        ax[0].plot(al, -be, color=line.get_color())
    ax[0].set(xlabel=r"$\alpha$ / M", ylabel=r"$\beta$ / M", aspect="equal",
              title="Shadow vs spin (edge-on, $\\theta_0=90^\\circ$)")
    ax[0].legend()
    ax[0].grid(alpha=0.3)

    a = 0.9
    for th in (17, 45, 90):
        al, be = shadow_curve(a, th)
        line, = ax[1].plot(al, be, label=fr"$\theta_0$ = {th}°")
        ax[1].plot(al, -be, color=line.get_color())
    ax[1].set(xlabel=r"$\alpha$ / M", ylabel=r"$\beta$ / M", aspect="equal",
              title="Shadow vs inclination (a = 0.9)")
    ax[1].legend()
    ax[1].grid(alpha=0.3)
    plt.tight_layout()
    plt.savefig("kerr_shadow.png", dpi=150)
    print("Saved kerr_shadow.png")


if __name__ == "__main__":
    run_checks()
    make_plot()
