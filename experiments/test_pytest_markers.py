import pytest


@pytest.mark.smoke
@pytest.mark.regression
def test_first():
    assert True


@pytest.mark.regression
def test_second():
    assert True


@pytest.mark.smoke
def test_third():
    assert True


def test_fourth():
    assert True

