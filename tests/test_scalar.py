
import math
import pytest

from fieldcheck.core import ndvi_value


# 1. Usable measurements
@pytest.mark.parametrize(
    "red, nir, expected",
    [
        (0.2, 0.6, 0.5),    # positive
        (0.6, 0.2, -0.5),   # negative
        (0.3, 0.3, 0.0),    # zero
    ],
)
def test_usable_values(red, nir, expected):
    assert ndvi_value(red, nir, 0) == pytest.approx(expected)


# 2. Excluded quality
def test_excluded_quality():
    assert math.isnan(ndvi_value(0.2, 0.8, 1))


# 3. Nonfinite bands
@pytest.mark.parametrize(
    "red, nir",
    [
        (float("nan"), 0.4),
        (0.4, float("nan")),
        (float("inf"), 0.4),
        (0.4, float("inf")),
    ],
)
def test_nonfinite_bands(red, nir):
    assert math.isnan(ndvi_value(red, nir, 0))


# 4. Out-of-range bands
@pytest.mark.parametrize(
    "red, nir",
    [
        (-0.1, 0.4),
        (0.4, -0.1),
        (1.1, 0.4),
        (0.4, 1.1),
    ],
)
def test_out_of_range_bands(red, nir):
    assert math.isnan(ndvi_value(red, nir, 0))


# 5. Zero sum
def test_zero_sum():
    assert math.isnan(ndvi_value(0.0, 0.0, 0))


# 6. Unknown quality code
def test_unknown_quality_code():
    with pytest.raises(ValueError):
        ndvi_value(0.2, 0.8, 2)


# 7. Grenzwerte 0 und 1
@pytest.mark.parametrize(
    "red, nir, expected",
    [
        (0.0, 1.0, 1.0),
        (1.0, 0.0, -1.0),
        (1.0, 1.0, 0.0),
    ],
)
def test_boundary_values(red, nir, expected):
    assert ndvi_value(red, nir, 0) == pytest.approx(expected)

def test_negative_infinity():
    assert math.isnan(ndvi_value(float("-inf"), 0.4, 0))


@pytest.mark.parametrize("quality", [-1, 2, 99])
def test_invalid_quality_codes(quality):
    with pytest.raises(ValueError):
        ndvi_value(0.2, 0.8, quality)


def test_very_small_valid_values():
    result = ndvi_value(0.000001, 0.000003, 0)
    assert result == pytest.approx(0.5)
