"""Small regressions for the all-phase envelope and independent tensor assembly."""
import numpy as np
from verification.overlap_field import Axis,Sheet,Field,grid,L
from verification.overlap_cone import Cone
from verification.overlap_direct_fe import Direct
from verification.overlap_run import budget


def test_common_mode_and_finite_element_spline_moments():
    ax=Axis(32,True)
    assert np.max(abs(ax.symbol[:,0]-[1,0,0]))<1e-13
    f=Field(Sheet(20,5,5),ax,3e-5)
    assert f.symdef<1e-10
    assert abs(f.free[0]-1.493833022071262)<5e-7
    c=Cone(f)
    bracket=budget(c,L/ax.n,32,.00062)
    assert 0<bracket['Klo']<=bracket['Khi']
    assert bracket['pressure_min']>0 and bracket['mass_error']<1e-9


def test_direct_assembly_contact_discovery_and_energy():
    ax=Axis(32,True)
    f=Field(Sheet(20,5,5),ax,3e-5)
    c=Cone(f,grid(8,8))
    density=.00065
    c.set_density(density)
    estimate=c.witness(0,True)
    direct=Direct(64,30,f.stress,16)
    work,_,result=direct.solve(density,0.)
    # The prescribed projection normalizations differ by the interpolation
    # of the analytic free mode; compare energies away from their zero.
    assert abs(work-estimate['target_stationarity_energy'])<2e-9
    assert min(result['pressure_per_length'])>0
    assert min(p[1] for p in result['contact_points'])<1e-6
    assert max(p[1] for p in result['contact_points'])>20-1e-6
