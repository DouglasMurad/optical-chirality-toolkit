# Equations and assumptions

[Back to the toolkit](../README.md)

## Time convention

The default convention represents the physical electric field as

$$
\mathbf{E}_{\mathrm{phys}}(\mathbf{r},t)
= \operatorname{Re}\!\left[\mathbf{E}(\mathbf{r})\,e^{-i\omega t}\right].
$$

For peak phasors in vacuum, the time averaged optical chirality density is

$$
C=-\frac{\varepsilon_0\omega}{2}
\,\operatorname{Im}\!\left(\mathbf{E}^{*}\cdot\mathbf{B}\right),
\qquad \omega=2\pi f=\frac{2\pi c}{\lambda_0}.
$$

The star denotes complex conjugation. The calculation includes all three Cartesian components.

$$
\mathbf{E}^{*}\cdot\mathbf{B}
= E_x^{*}B_x + E_y^{*}B_y + E_z^{*}B_z
$$

Supply $\mathbf{E}$ in V/m and $\mathbf{B}$ in tesla. The API converts the vacuum wavelength from nm to metres. The resulting $C$ has units of $\mathrm{J/m^4}$. The right panel shows the squared electric field.

$$
\lvert\mathbf{E}\rvert^2
= \lvert E_x\rvert^2 + \lvert E_y\rvert^2 + \lvert E_z\rvert^2
$$

For $e^{+i\omega t}$, use the positive coefficient. Switching representations conjugates both phasors and reverses the sign of the imaginary part. The physical $C$ stays the same. Changing only the flag reverses the result. Check a known plane wave before assigning polarisation labels, which depend on viewing direction.

The vacuum expression uses $\varepsilon_0$. Dispersive or absorbing media can require a different definition. A reference table only changes the normalisation.

## Plane wave reference

Consider propagation along $+z$ with $h=\pm1$ in the negative time convention.

$$
\mathbf{E}=\frac{E_0}{\sqrt{2}}\left(\hat{\mathbf{x}}+ih\,\hat{\mathbf{y}}\right),
\qquad
\mathbf{B}=\frac{\hat{\mathbf{z}}\times\mathbf{E}}{c}
=-\frac{ih}{c}\mathbf{E}.
$$

Substitution gives the signed plane wave density and the reference magnitude.

$$
C_{\mathrm{pw}}=h\,\frac{\pi\varepsilon_0 E_0^2}{\lambda_0},
\qquad
\lvert C_{\mathrm{ref}}\rvert=\frac{\pi\varepsilon_0 E_0^2}{\lambda_0}.
$$

$E_0$ is the norm of the complex peak vector. Using a single transverse component would halve the denominator for circular polarisation. At $E_0=1\,\mathrm{V/m}$ and $\lambda_0=600\,\mathrm{nm}$, the magnitude is approximately $4.636\times10^{-5}\,\mathrm{J/m^4}$. Ratios above one are possible because the reference amplitude is fixed.

## Four wave benchmark

Each wave has a peak vector magnitude of 1 V/m. For propagation along a unit vector $\hat{\mathbf{n}}$ in the XY plane, the polarisation and wave number are

$$
\mathbf{p}_h=\frac{\hat{\mathbf{z}}+ih\,(\hat{\mathbf{n}}\times\hat{\mathbf{z}})}{\sqrt{2}},
\qquad k=\frac{2\pi}{\lambda_0}.
$$

Multiply the polarisation by $E_0 e^{ik\hat{\mathbf{n}}\cdot\mathbf{r}}$. Compute $\mathbf{B}$ for each wave before summing the fields.

| Direction | h |
| --- | ---: |
| +x | +1 |
| +y | +1 |
| +x | −1 |
| −y | −1 |

Cross terms between opposite helicities contribute no imaginary part to $\mathbf{E}^{*}\cdot\mathbf{B}$. Normalising to one constituent wave gives

$$
\begin{aligned}
\frac{C(x,y)}{\lvert C_{\mathrm{ref}}\rvert}
&= \cos\!\left[k(x-y)\right]-\cos\!\left[k(x+y)\right] \\
&= 2\sin(kx)\sin(ky).
\end{aligned}
$$

Use the same length unit for $x$, $y$ and $\lambda_0$. The map spans two wavelengths per axis. Its spatial mean vanishes by symmetry even though the local extrema are $\pm 2$.

## Reference spectrum

Save this illustrative signed spectrum as `reference.csv` without a header. Column one is vacuum wavelength in nm. Column two is C in J/m⁴.

```csv
550,-5.0e-5
650,-4.2e-5
```

```sh
python chirality.py --demo --table reference.csv --wavelength-nm 600 --out calibrated
```

At 600 nm the denominator is $4.6\times10^{-5}\,\mathrm{J/m^4}$. The code linearly interpolates the signed values and then takes the absolute value. It rejects extrapolation, a zero denominator and nonincreasing wavelengths. Inspect small denominators near sign changes because they can amplify noise.

## Volume averages

For cell values $C_i$ and positive cell volumes $V_i$, the volume average is

$$
\langle C\rangle_V = \frac{\displaystyle\sum_{i=1}^{N} C_i V_i}
{\displaystyle\sum_{i=1}^{N} V_i}.
$$

The input arrays must have matching shapes.

```python
from chirality import volume_average

print(volume_average([-2.0, 2.0], [1.0, 3.0]))  # 1.0
```

Use appropriate integration weights for finite element samples. An XY slice alone cannot determine a volume average.

## Further reading

[Chiral Light Design and Detection Inspired by Optical Antenna Theory](https://pubs.acs.org/nalefd/article/18/8/4633/1261417/Chiral-Light-Design-and-Detection-Inspired-by), Nano Letters (2018). The vacuum form above uses $\mathbf{D}=\varepsilon_0\mathbf{E}$.
