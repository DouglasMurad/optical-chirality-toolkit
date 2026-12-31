# Optical Chirality Toolkit

The electric field can be strongest where optical chirality is zero. This Python toolkit plots normalised optical chirality alongside the squared electric field magnitude. It calculates the time-averaged optical chirality density $C$ in vacuum from the complex phasors of the electric field $\mathbf{E}$ and magnetic flux density $\mathbf{B}$.

![At the centre, the chirality map on the left is white (zero) and the squared field map on the right is yellow (maximum).](docs/maps.png)

In this example, four plane waves interfere in vacuum at a wavelength of 600 nm. At the centre, $\lvert\mathbf{E}\rvert^2$ reaches its maximum of $10\,\mathrm{V^2/m^2}$, yet the chirality density is zero. The normalised chirality reaches $+2$ at $(0.15, 0.15)\,\mathrm{\mu m}$ and $-2$ at $(-0.15, 0.15)\,\mathrm{\mu m}$.

## Reading the maps

The left panel shows $C/\lvert C_{\mathrm{ref}}\rvert$. For peak phasors with time dependence $e^{-i\omega t}$, the density is

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/equations/chirality-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="docs/equations/chirality.svg">
    <img alt="C = −(ε₀ω/2) Im(E* · B)" src="docs/equations/chirality.svg">
  </picture>
</p>

By default, the demo uses one of the four circularly polarised waves as the reference. Dividing by $\lvert C_{\mathrm{ref}}\rvert$ preserves the sign of $C$. The right panel shows the squared magnitude of the electric field phasor, $\lvert\mathbf{E}\rvert^2$.

[See the derivation and sign conventions](docs/theory.md)

## Run the example

The demo requires Python 3.11 or later and runs without COMSOL. Open PowerShell in the repository root and run the following commands.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe chirality.py --demo --out results
```

On Linux or macOS, use `python3 -m venv .venv` and replace `.\.venv\Scripts\python.exe` with `.venv/bin/python` throughout this guide.

The demo samples a 161 × 161 grid (25,921 points). Choose a new output directory for each run to avoid overwriting previous results.

| File | Contents |
| --- | --- |
| `results/maps.png` | Normalised chirality and squared field magnitude with separate colour scales |
| `results/fields.csv` | Coordinates in µm, chirality density in J/m⁴, normalised chirality and squared field magnitude in V²/m² |
| `results/phasors.csv` | Reusable example input with real and imaginary components, generated in demo mode |

## Process exported fields

First, read the phasors that the demo just saved.

```powershell
.\.venv\Scripts\python.exe chirality.py --input results/phasors.csv --wavelength-nm 600 --time minus --amplitude 1 --out replay
```

The two runs should produce identical `fields.csv` files.

The toolkit reads CSV files and cannot open COMSOL models directly. To use your own data, export the complex fields at one frequency on a single plane parallel to the $xy$ plane. Use this exact header.

```csv
x_um,y_um,Ex_re,Ex_im,Ey_re,Ey_im,Ez_re,Ez_im,Bx_re,Bx_im,By_re,By_im,Bz_re,Bz_im
```

Supply peak phasors for $\mathbf{E}$ in V/m and $\mathbf{B}$ in tesla at the same points. Magnitudes alone omit the relative phase. For samples in vacuum, convert magnetic field strength $\mathbf{H}$ to flux density using

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/equations/flux-density-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="docs/equations/flux-density.svg">
    <img alt="B = μ₀H in vacuum" src="docs/equations/flux-density.svg">
  </picture>
</p>

* **Grid.** Include every coordinate pair exactly once, in any order. Use a complete rectangular grid with at least two distinct coordinates per axis, in µm.
* **Wavelength.** Give the vacuum wavelength in nm using `--wavelength-nm`.
* **Reference.** Set `--amplitude` to the norm of the reference wave’s peak electric field phasor in V/m. Alternatively, supply a [reference spectrum](docs/theory.md#reference-spectrum) with `--table`. This choice affects only the normalisation.

### Choose the time convention

For imported data, `--time` must match the phasors in the CSV. Choosing the other convention for the same input reverses the sign of $C$.

| Source | Time dependence | Option |
| --- | --- | --- |
| Default demo CSV | $e^{-i\omega t}$ | `--time minus` |
| [Native COMSOL frequency-domain fields](https://www.comsol.com/blogs/visualization-2d-axisymmetric-electromagnetics-models) | $e^{+i\omega t}$ | `--time plus` |

If you conjugated the fields during export, use the convention of the resulting phasors. For points inside materials, check whether the [vacuum expression applies](docs/theory.md#scope) before interpreting the result.

## Check a single plane wave

Start `.\.venv\Scripts\python.exe` from the repository root. This example describes a circularly polarised wave travelling along $+z$.

```python
import numpy as np
from chirality import C0, density, reference

e = np.array([1, 1j, 0]) / np.sqrt(2)
b = np.cross([0, 0, 1], e) / C0
print(round(density(e, b, 600) / reference(600, 1), 6))  # 1.0
```

Replace `1j` with `-1j` and rerun the calculation from `e` onwards. The result becomes −1.0. For linear polarisation, set `e = np.array([1, 0, 0])` and recompute `b` and the ratio. The result is zero.

## Verification

Return to the terminal and run the test suite.

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

The tests compare the full normalised chirality map with the [analytical solution](docs/theory.md#four-wave-benchmark) for both time conventions. They also check the squared field magnitude at the centre, individual plane waves, reference interpolation, volume averages and CSV handling.

## Keeping data private

The tracked examples are synthetic. Store real exports and reference tables outside this checkout. The Git ignore rules allow only named project files by default. Review staged changes before committing, especially if replacing the example figure.
