import tempfile
import unittest
from pathlib import Path

import numpy as np

import chirality as c


class Physics(unittest.TestCase):
    def test_circular_sign_and_scale(self):
        for h in (-1, 1):
            e = np.array([1, 1j*h, 0]) / np.sqrt(2)
            b = np.cross([0, 0, 1], e) / c.C0
            expected = h * np.pi * c.EPS0 / 600e-9
            for scale in (1, 3):
                self.assertAlmostEqual(c.density(scale*e, scale*b, 600) / expected, scale**2)
                self.assertAlmostEqual(c.reference(600, scale) / abs(expected), scale**2)

    def test_linear(self):
        self.assertEqual(c.density([1, 0, 0], [0, 1/c.C0, 0], 600), 0)

    def test_interference(self):
        for convention in ('minus', 'plus'):
            x, y, e, b = c.synthetic(500, convention)
            expected = 2*np.sin(4*np.pi*x)*np.sin(4*np.pi*y)
            actual = c.density(e, b, 500, convention) / c.reference(500, 1)
            np.testing.assert_allclose(actual, expected, atol=1e-13)
            self.assertAlmostEqual(np.sum(abs(e[80, 80])**2), 10)

    def test_wavelength(self):
        self.assertAlmostEqual(c.reference(500, 1)/c.reference(1000, 1), 2)

    def test_invalid_fields(self):
        for e in ([1, 2], [1, np.nan, 0], [[0, 0, 1]]):
            with self.assertRaises(ValueError):
                c.density(e, [0, 1, 0], 600)
        with self.assertRaises(ValueError):
            c.reference(600, 0)

    def test_signed_reference(self):
        table = [[500, -3], [700, 1]]
        self.assertEqual(c.table_reference(table, 600), 1)
        for wl in (499, 650, 701):
            with self.assertRaises(ValueError):
                c.table_reference(table, wl)
        with self.assertRaises(ValueError):
            c.table_reference(table[::-1], 600)

    def test_average(self):
        self.assertEqual(c.volume_average([-2, 2], [1, 3]), 1)
        with self.assertRaises(ValueError):
            c.volume_average([-2, 2], [1, 0])


class Grid(unittest.TestCase):
    def test_roundtrip_and_invalid_rows(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / 'grid.csv'
            grid = [v[:2, :3] for v in c.synthetic(600, 'minus')]
            c.save_grid(path, *grid)
            header, *rows = path.read_text().splitlines()
            path.write_text('\n'.join([header, *rows[::-1]]))
            for a, b in zip(c.read_grid(path), grid, strict=True):
                np.testing.assert_array_equal(a, b)
            for bad in ([header, *rows[:-1]], [header, *rows[:-1], rows[0]],
                        ['invalid', *rows]):
                path.write_text('\n'.join(bad))
                with self.assertRaises(ValueError):
                    c.read_grid(path)


if __name__ == '__main__':
    unittest.main()
