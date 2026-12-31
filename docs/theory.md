# Equations and assumptions

[Back to the toolkit](../README.md)

## Time convention

The demo and the `density` function use $e^{-i\omega t}$ by default. For a monochromatic wave, the physical electric field is

$$
\mathbf{E}_{\mathrm{phys}}(\mathbf{r},t)
= \mathrm{Re}\left[\mathbf{E}(\mathbf{r})\,e^{-i\omega t}\right].
$$

For peak phasors in vacuum, the time-averaged optical chirality density is

$$
C=-\frac{\varepsilon_0\omega}{2}
\,\mathrm{Im}\left(\mathbf{E}^{\ast}\cdot\mathbf{B}\right),
\qquad \omega=2\pi f=\frac{2\pi c}{\lambda_0}.
$$

The star denotes complex conjugation. The calculation includes all three Cartesian components.

$$
\mathbf{E}^{\ast}\cdot\mathbf{B}
= E_x^{\ast}B_x + E_y^{\ast}B_y + E_z^{\ast}B_z
$$

Supply $\mathbf{E}$ in V/m and $\mathbf{B}$ in tesla. The toolkit takes the vacuum wavelength $\lambda_0$ in nm and returns $C$ in $\mathrm{J/m^4}$.

### Why the sign depends on the input

For phasors defined with $e^{+i\omega t}$, the coefficient in the expression for $C$ becomes positive. Representing the same physical fields in this convention conjugates both phasors. The imaginary part also changes sign, so $C$ stays the same.

The demo makes this conversion when you choose `--time plus`. For a CSV import, the toolkit uses the phasors as supplied. Changing `--time` alone reverses the sign of $C$. Use a plane wave of known polarisation to check the sign. State the viewing direction when assigning handedness.

## Squared electric field magnitude

The right panel of the [example figure](../README.md) shows the squared norm of the peak phasor.

$$
\lvert\mathbf{E}\rvert^2
= \lvert E_x\rvert^2 + \lvert E_y\rvert^2 + \lvert E_z\rvert^2
$$

The time average of the squared physical field over one cycle is half this value.

$$
\left\langle\lvert\mathbf{E}_{\mathrm{phys}}\rvert^2\right\rangle_t
= \frac{1}{2}\lvert\mathbf{E}\rvert^2
$$

## Plane-wave reference

Consider a circularly polarised wave travelling along $+z$ with time dependence $e^{-i\omega t}$. The parameter $h=\pm1$ selects one of the two helicities.

$$
\mathbf{E}=\frac{E_0}{\sqrt{2}}\left(\hat{\mathbf{x}}+ih\,\hat{\mathbf{y}}\right),
\qquad
\mathbf{B}=\frac{\hat{\mathbf{z}}\times\mathbf{E}}{c}
=-\frac{ih}{c}\mathbf{E}.
$$

Substitution gives the signed chirality density and the reference magnitude.

$$
C_{\mathrm{pw}}=h\,\frac{\pi\varepsilon_0 E_0^2}{\lambda_0},
\qquad
\lvert C_{\mathrm{ref}}\rvert=\frac{\pi\varepsilon_0 E_0^2}{\lambda_0}.
$$

Here $E_0=\sqrt{\lvert E_x\rvert^2+\lvert E_y\rvert^2+\lvert E_z\rvert^2}$ is the norm of the peak electric field phasor. Using the amplitude of just one transverse component for this wave would halve the denominator and double the normalised result.

At $E_0=1\,\mathrm{V/m}$ and $\lambda_0=600\,\mathrm{nm}$, the reference magnitude is approximately $4.636\times10^{-5}\,\mathrm{J/m^4}$. The `--amplitude` option sets this reference amplitude. It leaves the simulated fields unchanged.

## Four-wave benchmark

The demo superposes four coherent plane waves. Each has $E_0=1\,\mathrm{V/m}$ and the same initial phase. For propagation along a unit vector $\hat{\mathbf{n}}$ in the $xy$ plane, the polarisation vector and wavenumber are

$$
\mathbf{p}_h=\frac{\hat{\mathbf{z}}+ih\,(\hat{\mathbf{n}}\times\hat{\mathbf{z}})}{\sqrt{2}},
\qquad k=\frac{2\pi}{\lambda_0}.
$$

For each row below, calculate the fields before summing over the four waves.

$$
\mathbf{E}_h(\mathbf{r})=E_0\mathbf{p}_h e^{ik\hat{\mathbf{n}}\cdot\mathbf{r}},
\qquad
\mathbf{B}_h(\mathbf{r})=\frac{\hat{\mathbf{n}}\times\mathbf{E}_h(\mathbf{r})}{c}.
$$

| Direction | h |
| --- | ---: |
| +x | +1 |
| +y | +1 |
| +x | −1 |
| −y | −1 |

When the waves have opposite helicities, their paired cross terms cancel in the imaginary part of $\mathbf{E}^{\ast}\cdot\mathbf{B}$. Taking one constituent wave as the reference gives

$$
\begin{aligned}
\frac{C(x,y)}{\lvert C_{\mathrm{ref}}\rvert}
&= \cos\!\left[k(x-y)\right]-\cos\!\left[k(x+y)\right] \\
&= 2\sin(kx)\sin(ky).
\end{aligned}
$$

Use the same unit of length for $x$, $y$ and $\lambda_0$. The chirality map spans two wavelengths along each axis and has a spatial mean of zero by symmetry. Its extrema of $\pm 2$ compare the field with one constituent wave. The local energy density can differ from that of the reference.

The same superposition gives an independent check on the second map.

$$
\frac{\lvert\mathbf{E}\rvert^2}{E_0^2}
=2+4\cos(kx)\cos(ky)+4\cos^2(ky).
$$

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

$$
\langle C\rangle_V = \frac{\displaystyle\sum_{i=1}^{N} C_i V_i}
{\displaystyle\sum_{i=1}^{N} V_i}.
$$

The Python function `volume_average` expects arrays of the same shape.

```python
from chirality import volume_average

print(volume_average([-2.0, 2.0], [1.0, 3.0]))  # 1.0
```

For finite element data, use the appropriate volume integration weights. A single planar slice cannot determine a volume average.

## Scope

The toolkit uses the vacuum relation $\mathbf{D}=\varepsilon_0\mathbf{E}$. It applies the same formula to every sample, including any points inside materials. For data that cross an interface, identify the vacuum points before interpreting the map. Dispersive or absorbing media can require a different expression for chirality density. Changing the reference spectrum only rescales the result.

## Further reading

* L. V. Poulikakos and D. J. Norris (2018). [Chiral Light Design and Detection Inspired by Optical Antenna Theory](https://doi.org/10.1021/acs.nanolett.8b00083). *Nano Letters* **18**, 4633 to 4640.
* J. E. Vázquez-Lozano and A. Martínez (2018). [Optical Chirality in Dispersive and Lossy Media](https://doi.org/10.1103/PhysRevLett.121.043901). *Physical Review Letters* **121**, 043901.
