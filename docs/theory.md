# Equations and assumptions

[Back to the toolkit](../README.md)

## Time convention

For peak phasors with physical field Re[E exp(−iωt)] in vacuum, the time averaged optical chirality density is

**C = −ε₀ π f Im(E* · B)**, with f = c / λ₀.

Conjugate each Cartesian component of E before taking the dot product. E is in V/m, B in T and f in Hz. C has units J/m⁴. The API accepts the vacuum wavelength in nm and converts it internally. The map on the right plots the sum of squared component magnitudes. Power flux requires additional information.

For exp(+iωt), use the positive coefficient. Switching representations for the same field conjugates both phasors and reverses the sign of the imaginary part. The physical C then stays the same. Changing only the flag reverses the result. Check a known plane wave before assigning polarisation labels, which depend on viewing direction.

This implementation uses ε₀. Dispersive or absorbing media can require a different definition. A reference table only changes the normalisation.

## Plane wave reference

Take a wave propagating along +z with E = E₀(1, ih, 0)/√2 and h = ±1 in the negative time convention. B = ẑ × E / c = −ih E / c. Substitution gives

**C = h ε₀ π E₀² / λ₀**.

The denominator is the magnitude of this expression. E₀ is the norm of the complex peak vector. Using a single transverse component instead would halve the denominator for circular polarisation. For E₀ = 1 V/m at 600 nm the magnitude is about 4.636 × 10⁻⁵ J/m⁴. Ratios above one are possible because the reference amplitude is fixed.

## Four wave benchmark

Each wave has unit vector amplitude in V/m. For unit propagation direction n, its polarisation vector is (ẑ + ih n × ẑ)/√2. Multiply by exp(ik n · r), where k = 2π/λ₀. Compute B for each wave before summing the fields.

| Direction | h |
| --- | ---: |
| +x | +1 |
| +y | +1 |
| +x | −1 |
| −y | −1 |

The opposite helicity cross terms contribute no imaginary part to E* · B. The two same helicity pairs give the following result when normalised to one constituent wave.

**C / |Cref| = cos(k(x − y)) − cos(k(x + y)) = 2 sin(kx) sin(ky)**

Use the same length unit for x, y and λ₀. The map spans two wavelengths per axis. Its spatial mean vanishes by symmetry even though the local extrema are ±2.

## Reference spectrum

Save this illustrative signed spectrum as `reference.csv` without a header. Column one is vacuum wavelength in nm. Column two is C in J/m⁴.

```csv
550,-5.0e-5
650,-4.2e-5
```

```sh
python chirality.py --demo --table reference.csv --wavelength-nm 600 --out calibrated
```

At 600 nm the denominator is 4.6 × 10⁻⁵ J/m⁴. The code linearly interpolates the signed values and then takes the absolute value. It rejects extrapolation, a zero denominator and nonincreasing wavelengths. Inspect small denominators near sign changes because they can amplify noise.

## Volume averages

For cell values Cᵢ and positive physical volumes Vᵢ, use Σ(Cᵢ Vᵢ) / ΣVᵢ. The input arrays must have matching shapes.

```python
from chirality import volume_average

print(volume_average([-2.0, 2.0], [1.0, 3.0]))  # 1.0
```

Use appropriate integration weights for finite element samples. An XY slice alone cannot determine a volume average.

## Further reading

[Chiral Light Design and Detection Inspired by Optical Antenna Theory](https://pubs.acs.org/nalefd/article/18/8/4633/1261417/Chiral-Light-Design-and-Detection-Inspired-by), Nano Letters (2018). The vacuum form above uses D = ε₀ E.
