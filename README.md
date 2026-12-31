# Optical Chirality Toolkit

Where does a strong electric field coincide with high optical chirality? This Python tool calculates signed optical chirality from complex electric and magnetic flux density phasors. It plots the result beside the squared electric field on the same spatial grid.

![Four interfering plane waves. Alternating red and blue regions show signed chirality. The brightest spot in the electric field map lies at a chirality zero.](docs/maps.png)

At the centre, $\lvert\mathbf{E}\rvert^2$ reaches $10\,\mathrm{V^2/m^2}$ while $C=0$. Move 0.15 µm along each positive axis to find a chirality maximum. Reflect that point across either axis and the sign reverses.

The example uses four analytical plane waves in vacuum at 600 nm. You can reproduce it without COMSOL.

## Optical chirality

For peak phasors in vacuum with time dependence $e^{-i\omega t}$, the time averaged chirality density is

$$
C = -\frac{\varepsilon_0\omega}{2}
\,\operatorname{Im}\!\left(\mathbf{E}^{*}\cdot\mathbf{B}\right).
$$

The left panel shows $C/\lvert C_{\mathrm{ref}}\rvert$. The reference is a single circularly polarised plane wave. Dividing by its magnitude preserves the sign of the local chirality.

[See the derivation and sign conventions](docs/theory.md)

## Run the example

Use Python 3.11 or later. From the repository root, run the following in PowerShell.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe chirality.py --demo --out results
```

On Linux or macOS, create the environment with `python3 -m venv .venv` and use `.venv/bin/python` for the remaining commands. The examples below assume you have activated the environment.

Each run needs a new output directory. The demo writes 25,921 samples on a 161 × 161 grid.

| File | Contents |
| --- | --- |
| `results/maps.png` | Normalised chirality and squared field with separate colour scales |
| `results/fields.csv` | Coordinates in µm, C in J/m⁴, signed normalised C and squared field in V²/m² |
| `results/phasors.csv` | Reusable example input with real and imaginary components, generated in demo mode |

## Process exported fields

Use the demo CSV to try the import workflow first.

```sh
python chirality.py --input results/phasors.csv --wavelength-nm 600 --time minus --amplitude 1 --out replay
```

The two runs should produce identical `fields.csv` files. To use a solver export, prepare a single frequency and a single XY plane with this exact header.

```csv
x_um,y_um,Ex_re,Ex_im,Ey_re,Ey_im,Ez_re,Ez_im,Bx_re,Bx_im,By_re,By_im,Bz_re,Bz_im
```

* Supply peak phasors for E in V/m and B in tesla at the same points. Magnitudes alone lose the relative phase. If your solver gives H, convert it using the appropriate constitutive relation.
* Provide every coordinate pair once on a rectangular grid with at least two distinct values per axis. Rows can be in any order. Both coordinates are in µm.
* Set the vacuum wavelength in nm. Choose `--time minus` for $e^{-i\omega t}$ or `--time plus` for $e^{+i\omega t}$. Check the convention in the export before interpreting the sign.
* Set `--amplitude` to the peak vector magnitude of a reference circular plane wave in V/m. Alternatively, use `--table` with a [reference spectrum](docs/theory.md).

The tool reads CSV exports. It does not open MPH files or run a solver. Its vacuum expression needs separate physical justification inside materials.

## Check a single plane wave

```python
import numpy as np
from chirality import C0, density, reference

e = np.array([1, 1j, 0]) / np.sqrt(2)
b = np.cross([0, 0, 1], e) / C0
print(round(density(e, b, 600) / reference(600, 1), 6))  # 1.0
```

Replace `1j` with `-1j` to obtain −1.0. For linear polarisation use `e = np.array([1, 0, 0])` and recompute B. The result is zero.

## Verification

```sh
python -m unittest discover -s tests -v
```

The tests compare the complete synthetic map against a closed form for both time conventions. They also check plane waves, reference interpolation, weighted averages and grid handling. See the [equations and assumptions](docs/theory.md) for the derivation and limitations.

## Keeping data private

The tracked examples are synthetic. Store real exports and reference tables outside this checkout. The Git ignore rules allow only named project files by default. Review staged changes before committing, especially if replacing the example figure.
