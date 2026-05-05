import numpy as np
from transitmodel import model   

def test_model_runs():
    time = np.linspace(0, 30, 1000)
    flux = model(time, 0.05, 5, 0.5, 2)
    assert len(flux) == len(time)

def test_model_has_dip():
    time = np.linspace(0, 30, 1000)
    flux = model(time, 0.05, 5, 0.5, 2)
    assert np.min(flux) < 1