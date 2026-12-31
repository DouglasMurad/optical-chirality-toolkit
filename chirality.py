"""Optical chirality from complex peak phasors in vacuum, using SI units."""
import argparse
from pathlib import Path

import numpy as np

C0 = 299792458.0
EPS0 = 8.8541878188e-12
HEADER = "x_um,y_um," + ",".join(
    f"{field}{axis}_{part}" for field in "EB" for axis in "xyz" for part in ("re", "im")
)


def positive(number):
    n = float(number)
    if not np.isfinite(n) or n <= 0:
        raise ValueError("Expected a finite positive value")
    return n


def density(e, b, wavelength_nm, convention="minus"):
    """Return C in J/m^4, reducing only the final Cartesian dimension."""
    e, b = np.asarray(e, complex), np.asarray(b, complex)
    if e.shape != b.shape or e.shape[-1:] != (3,) or not e.size:
        raise ValueError("E and B must have matching nonempty (..., 3) shapes")
    if not np.isfinite(e).all() or not np.isfinite(b).all():
        raise ValueError("Nonfinite field component")
    if convention not in ("minus", "plus"):
        raise ValueError("Choose minus or plus for the time exponent")
    frequency = C0 * 1e9 / positive(wavelength_nm)
    sign = -1 if convention == "minus" else 1
    with np.errstate(over="raise", invalid="raise"):
        return sign * EPS0 * np.pi * frequency * np.sum(e.conj() * b, axis=-1).imag


def reference(wavelength_nm, amplitude):
    """Magnitude of vacuum circular plane wave chirality for a peak vector norm."""
    return EPS0 * np.pi * 1e9 * positive(amplitude)**2 / positive(wavelength_nm)


def table_reference(table, wavelength_nm):
    """Interpolate a signed reference without extrapolating."""
    table = np.asarray(table, float)
    wl = positive(wavelength_nm)
    if table.ndim != 2 or table.shape[1] != 2 or len(table) < 2 or not np.isfinite(table).all():
        raise ValueError("Expected a finite two-column reference table")
    x, y = table.T
    if x[0] <= 0 or np.any(np.diff(x) <= 0) or not x[0] <= wl <= x[-1]:
        raise ValueError("Use increasing positive wavelengths spanning the requested value")
    return positive(abs(np.interp(wl, x, y)))


def volume_average(values, volumes):
    """Average real local values with supplied physical cell volumes."""
    values, volumes = np.asarray(values), np.asarray(volumes)
    if (values.shape != volumes.shape or not values.size or np.iscomplexobj(values)
            or np.iscomplexobj(volumes) or not np.isfinite(values).all()
            or not np.isfinite(volumes).all() or np.any(volumes <= 0)):
        raise ValueError("Supply finite real values and matching positive volumes")
    return np.average(values, weights=volumes)


def synthetic(wavelength_nm, convention):
    """Superpose four exact transverse vacuum plane waves on a square grid."""
    wl = positive(wavelength_nm) / 1000
    x, y = np.meshgrid(*([np.linspace(-wl, wl, 161)] * 2))
    e = np.zeros((*x.shape, 3), complex)
    b = np.zeros_like(e)
    z = np.array([0., 0., 1.])
    for direction, helicity in [([1, 0, 0], 1), ([0, 1, 0], 1),
                                ([1, 0, 0], -1), ([0, -1, 0], -1)]:
        pol = (z + 1j * helicity * np.cross(direction, z)) / np.sqrt(2)
        phase = 2 * np.pi * (direction[0]*x + direction[1]*y) / wl
        wave = np.exp(1j * phase[..., None]) * pol
        e += wave
        b += np.cross(direction, wave) / C0
    if convention == "plus":
        e, b = e.conj(), b.conj()
    return x, y, e, b


def read_grid(path):
    with Path(path).open(encoding="utf-8-sig") as stream:
        if stream.readline().strip() != HEADER:
            raise ValueError("Column names or order differ from the documented input")
        rows = np.loadtxt(stream, delimiter=",", ndmin=2)
    if rows.shape[1] != 14 or not np.isfinite(rows).all():
        raise ValueError("Expected 14 finite numeric columns")
    x, y = (np.unique(rows[:, i]) for i in (0, 1))
    if min(len(x), len(y)) < 2 or len(x)*len(y) != len(rows):
        raise ValueError("Expected a complete rectangular grid")
    values = np.full((len(y), len(x), 6), np.nan, complex)
    values[np.searchsorted(y, rows[:, 1]), np.searchsorted(x, rows[:, 0])] = (
        rows[:, 2::2] + 1j * rows[:, 3::2])
    if np.isnan(values).any():
        raise ValueError("Duplicate or missing point")
    return *np.meshgrid(x, y), values[..., :3], values[..., 3:]


def save_grid(path, x, y, e, b):
    components = np.concatenate([e, b], axis=-1).reshape(-1, 6)
    cols = np.stack([components.real, components.imag], axis=-1).reshape(-1, 12)
    np.savetxt(path, np.column_stack([x.ravel(), y.ravel(), cols]),
               delimiter=",", header=HEADER, comments="")


def figure(path, x, y, ratio, e2):
    import matplotlib
    matplotlib.use("Agg")
    from matplotlib import pyplot as plt
    from matplotlib.colors import LinearSegmentedColormap
    ink = "#19334a"
    signed = LinearSegmentedColormap.from_list("signed", [
        "#153975", "#3586bd", "#a9dae2", "#faf9f3", "#ffca92", "#dc553c", "#891d36"])
    fig, axes = plt.subplots(1, 2, figsize=(10, 4.65), layout="constrained")
    for ax, data, low, palette, title in [
            (axes[0], ratio, -1, signed, "Optical chirality   C / |Cref|"),
            (axes[1], e2, 0, "viridis", "Squared electric field   |E|²  (V²/m²)")]:
        bound = np.abs(data).max() or 1
        pic = ax.pcolormesh(x, y, data, shading="nearest", cmap=palette,
                            vmin=low*bound, vmax=bound, rasterized=True)
        ax.set(aspect="equal", xlabel="x (µm)", ylabel="y (µm)")
        ax.set_title(title, loc="left", color=ink, weight="bold", fontsize=12, pad=12)
        fig.colorbar(pic, ax=ax, shrink=.8)
    fig.savefig(path, dpi=180)
    plt.close(fig)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    src = p.add_mutually_exclusive_group(required=True)
    src.add_argument("--demo", action="store_true")
    src.add_argument("--input", type=Path)
    p.add_argument("--out", required=True, type=Path)
    p.add_argument("--wavelength-nm", type=positive)
    p.add_argument("--time", choices=["minus", "plus"])
    ref = p.add_mutually_exclusive_group()
    ref.add_argument("--amplitude", type=positive, help="Reference vector magnitude in V/m")
    ref.add_argument("--table", type=Path, help="Headerless wavelength_nm,C_ref CSV")
    a = p.parse_args()
    if a.input and not (a.wavelength_nm and a.time and (a.amplitude or a.table)):
        p.error("Specify wavelength, time convention and reference for imported fields")
    wl, convention = a.wavelength_nm or 600, a.time or "minus"
    try:
        x, y, e, b = synthetic(wl, convention) if a.demo else read_grid(a.input)
        denom = (table_reference(np.loadtxt(a.table, delimiter=",", ndmin=2), wl)
                 if a.table else reference(wl, a.amplitude or 1))
        with np.errstate(over="raise", invalid="raise", divide="raise"):
            c = density(e, b, wl, convention)
            ratio = c / denom
            e2 = np.sum(abs(e)**2, axis=-1)
        a.out.mkdir(parents=True, exist_ok=False)
        if a.demo:
            save_grid(a.out / "phasors.csv", x, y, e, b)
        np.savetxt(a.out / "fields.csv", np.column_stack(
            [v.ravel() for v in [x, y, c, ratio, e2]]), delimiter=",",
            header="x_um,y_um,C_J_per_m4,C_over_abs_Cref,E2_V2_per_m2", comments="")
        figure(a.out / "maps.png", x, y, ratio, e2)
    except (ValueError, OSError, ArithmeticError) as exc:
        p.error(str(exc))
    print(f"{x.size} samples | wavelength {wl:g} nm | time {convention} | reference {denom:.6g} J/m^4")
    print(f"C / |Cref| ranges from {ratio.min():.6g} to {ratio.max():.6g}")


if __name__ == "__main__":
    main()
