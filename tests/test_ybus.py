import numpy as np
from src.powerflow.ybus import build_ybus
from cases.three_bus import lines as lines3
from cases.two_bus import lines as lines2

def test_build_ybus_three_bus():
    result = build_ybus(lines3)
    expected = np.array([
        [2-14j, -2+4j, 0+10j],
        [-2+4j, 4-10j, -2+6j],
        [10j, -2+6j, 2-16j],
    ])
    assert np.allclose(result, expected)


def test_build_ybus_two_bus():
    result = build_ybus(lines2)
    expected = np.array([
        [2-4j, -2+4j],
        [-2+4j, 2-4j],
    ])
    assert np.allclose(result, expected)

def test_rows_sum_to_zero():
    result2 = np.sum(build_ybus(lines2), axis=1)
    expected2 = np.zeros(2)
    result3 = np.sum(build_ybus(lines3), axis=1)
    expected3 = np.zeros(3)
    assert np.allclose(result2, expected2)
    assert np.allclose(result3, expected3)