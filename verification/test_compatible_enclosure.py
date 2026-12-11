"""Directed rational check of a characteristic root, not FE."""
from compatible_enclosure import lap_determinant, lap_spectral_screen


def test_rational_shifted_lap_first_root():
    lo=lap_determinant('2.7635332369185689')
    hi=lap_determinant('2.7635332369185690')
    assert (lo[0]>0 and hi[1]<0) or (lo[1]<0 and hi[0]>0)
    assert lap_spectral_screen()
    print('det bounds at lower and upper:',*[tuple(float(y) for y in x) for x in (lo,hi)])
