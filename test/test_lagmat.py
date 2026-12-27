from lagmat import lagmat
import numpy as np
import numpy.testing as npt


def test1():
    A = np.array([1, 2, 3, 4])
    B = lagmat(A, [1, 2])
    C = np.array([[np.nan, np.nan], [1, np.nan], [2, 1], [3, 2]])
    npt.assert_array_equal(B, C)


def test_multiple_features_in_requested_lag_order():
    features = np.array([[1, 10], [2, 20], [3, 30], [4, 40]])
    # Each lag contributes both features, in the original feature order.
    expected = np.array([
        [np.nan, np.nan, 1, 10, np.nan, np.nan],
        [np.nan, np.nan, 2, 20, 1, 10],
        [1, 10, 3, 30, 2, 20],
        [2, 20, 4, 40, 3, 30],
    ])
    lags = [2, 0, 1]
    npt.assert_array_equal(lagmat(features, lags), expected)
    npt.assert_array_equal(lagmat(features.T, lags, orient='row'), expected.T)


def test_multiple_features_without_enough_history():
    features = np.array([[1, 10], [2, 20], [3, 30]])
    # A lag at or beyond the length of the series has no observations.
    expected = np.full((3, 6), np.nan)
    expected[:, :2] = features
    lags = [0, 3, 4]
    npt.assert_array_equal(lagmat(features, lags), expected)
    npt.assert_array_equal(lagmat(features.T, lags, orient='row'), expected.T)
