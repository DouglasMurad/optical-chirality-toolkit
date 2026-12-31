# Equations and assumptions

[Back to the toolkit](../README.md) · [LaTeX source](equations.tex)

## Time convention

The demo and the `density` function use $e^{-i\omega t}$ by default. For a monochromatic wave, the physical electric field is

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="equations/physical-field-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="equations/physical-field.svg">
    <img alt="E_phys(r, t) = Re[E(r) exp(−iωt)]" src="equations/physical-field.svg">
  </picture>
</p>

For peak phasors in vacuum, the time-averaged optical chirality density is

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="equations/chirality-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="equations/chirality.svg">
    <img alt="C = −(ε₀ω/2) Im(E* · B)" src="equations/chirality.svg">
  </picture>
</p>

The angular frequency $\omega$ is related to the frequency $f$ and vacuum wavelength $\lambda_0$ by

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="equations/frequency-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="equations/frequency.svg">
    <img alt="ω = 2πf = 2πc/λ₀" src="equations/frequency.svg">
  </picture>
</p>

The star denotes complex conjugation. The calculation includes all three Cartesian components.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="equations/components-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="equations/components.svg">
    <img alt="E* · B = Eₓ*Bₓ + Eᵧ*Bᵧ + E_z*B_z" src="equations/components.svg">
  </picture>
</p>

Supply $\mathbf{E}$ in V/m and $\mathbf{B}$ in tesla. The toolkit takes the vacuum wavelength $\lambda_0$ in nm and returns $C$ in $\mathrm{J/m^4}$.

### Why the sign depends on the input

For phasors defined with $e^{+i\omega t}$, the coefficient in the expression for $C$ becomes positive. Representing the same physical fields in this convention conjugates both phasors. The imaginary part also changes sign, so $C$ stays the same.

The demo makes this conversion when you choose `--time plus`. For a CSV import, the toolkit uses the phasors as supplied. Changing `--time` alone reverses the sign of $C$. Use a plane wave of known polarisation to check the sign. State the viewing direction when assigning handedness.

## Squared electric field magnitude

The right panel of the [example figure](../README.md) shows the squared norm of the peak phasor.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="equations/squared-field-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="equations/squared-field.svg">
    <img alt="|E|² = |Eₓ|² + |Eᵧ|² + |E_z|²" src="equations/squared-field.svg">
  </picture>
</p>

The time average of the squared physical field over one cycle is half this value.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="equations/cycle-average-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="equations/cycle-average.svg">
    <img alt="The cycle average of |E_phys|² is |E|²/2." src="equations/cycle-average.svg">
  </picture>
</p>

## Plane-wave reference

Consider a circularly polarised wave travelling along $+z$ with time dependence $e^{-i\omega t}$. The helicity parameter $h$ takes the value $+1$ or $-1$.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="equations/plane-wave-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="equations/plane-wave.svg">
    <img alt="E = E₀(x̂ + ihŷ)/√2. B = ẑ × E/c = −ihE/c." src="equations/plane-wave.svg">
  </picture>
</p>

Substitution gives the signed chirality density and the reference magnitude.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="equations/reference-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="equations/reference.svg">
    <img alt="C_pw = hπε₀E₀²/λ₀. |C_ref| = πε₀E₀²/λ₀." src="equations/reference.svg">
  </picture>
</p>

The amplitude $E_0$ is the norm of the peak electric field phasor.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="equations/amplitude-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="equations/amplitude.svg">
    <img alt="E₀ = √(|Eₓ|² + |Eᵧ|² + |E_z|²)" src="equations/amplitude.svg">
  </picture>
</p>

Using the amplitude of just one transverse component for this wave would halve the denominator and double the normalised result.

For a reference amplitude of $1\,\mathrm{V/m}$ at $600\,\mathrm{nm}$, the reference magnitude is approximately $4.636\times10^{-5}\,\mathrm{J/m^4}$. The `--amplitude` option sets this reference amplitude. It leaves the simulated fields unchanged.

## Four-wave benchmark

The demo superposes four coherent plane waves. All four have the same initial phase and a phasor amplitude of $1\,\mathrm{V/m}$. For propagation along a unit vector $\hat{\mathbf{n}}$ in the $xy$ plane, the polarisation vector and wavenumber are

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="equations/polarisation-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="equations/polarisation.svg">
    <img alt="p_h = (ẑ + ih(n̂ × ẑ))/√2. k = 2π/λ₀." src="equations/polarisation.svg">
  </picture>
</p>

For each row below, calculate the fields before summing over the four waves.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="equations/wave-fields-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="equations/wave-fields.svg">
    <img alt="E_h(r) = E₀ p_h exp(ik n̂ · r). B_h(r) = n̂ × E_h(r)/c." src="equations/wave-fields.svg">
  </picture>
</p>

| Direction | h |
| --- | ---: |
| +x | +1 |
| +y | +1 |
| +x | −1 |
| −y | −1 |

When the waves have opposite helicities, their paired cross terms cancel in the imaginary part of $\mathbf{E}^{\ast}\cdot\mathbf{B}$. Taking one constituent wave as the reference gives

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="equations/interference-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="equations/interference.svg">
    <img alt="C(x,y)/|C_ref| = cos[k(x − y)] − cos[k(x + y)] = 2 sin(kx) sin(ky)." src="equations/interference.svg">
  </picture>
</p>

Use the same unit of length for $x$, $y$ and $\lambda_0$. The chirality map spans two wavelengths along each axis and has a spatial mean of zero by symmetry. Its extrema of $\pm 2$ compare the field with one constituent wave. The local energy density can differ from that of the reference.

The same superposition gives an independent check on the second map.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="equations/field-check-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="equations/field-check.svg">
    <img alt="|E|²/E₀² = 2 + 4 cos(kx) cos(ky) + 4 cos²(ky)." src="equations/field-check.svg">
  </picture>
</p>

At the origin, the sine factors vanish and both cosines equal one. This explains why the centre has zero chirality and the maximum squared field magnitude.

## Reference spectrum

Use a headerless CSV with at least two rows of finite values. The first column must contain positive vacuum wavelengths in nm in strictly increasing order. The second contains signed reference densities in J/m⁴. The requested wavelength must fall within the table’s range.

Save this synthetic example as `reference.csv` in the repository root.

```csv
550,-5.0e-5
650,-4.2e-5
```

```powershell
.\.venv\Scripts\python.exe chirality.py --demo --table reference.csv --wavelength-nm 600 --out calibrated
```

The toolkit first interpolates the signed values linearly, then takes the absolute value. At 600 nm the interpolated density is $-4.6\times10^{-5}\,\mathrm{J/m^4}$, so the denominator is $4.6\times10^{-5}\,\mathrm{J/m^4}$. The toolkit rejects a zero denominator. Check values close to zero because division by a small reference can amplify noise.

## Volume averages

For cell values $C_i$ and positive cell volumes $V_i$, the volume average is

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="equations/volume-average-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="equations/volume-average.svg">
    <img alt="Volume average of C = sum of CᵢVᵢ divided by the sum of Vᵢ, from i = 1 to N." src="equations/volume-average.svg">
  </picture>
</p>

The Python function `volume_average` expects arrays of the same shape.

```python
from chirality import volume_average

print(volume_average([-2.0, 2.0], [1.0, 3.0]))  # 1.0
```

For finite element data, use the appropriate volume integration weights. A single planar slice cannot determine a volume average.

## Scope

The toolkit uses the vacuum relation between electric displacement and electric field.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="equations/displacement-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="equations/displacement.svg">
    <img alt="D = ε₀E in vacuum" src="equations/displacement.svg">
  </picture>
</p>

It applies the same formula to every sample, including any points inside materials. For data that cross an interface, identify the vacuum points before interpreting the map. Dispersive or absorbing media can require a different expression for chirality density. Changing the reference spectrum only rescales the result.

## Further reading

* L. V. Poulikakos and D. J. Norris (2018). [Chiral Light Design and Detection Inspired by Optical Antenna Theory](https://doi.org/10.1021/acs.nanolett.8b00083). *Nano Letters* **18**, 4633 to 4640.
* J. E. Vázquez-Lozano and A. Martínez (2018). [Optical Chirality in Dispersive and Lossy Media](https://doi.org/10.1103/PhysRevLett.121.043901). *Physical Review Letters* **121**, 043901.
