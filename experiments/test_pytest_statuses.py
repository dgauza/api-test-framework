import pytest


def test_passed():
    assert True


def test_failed():
    assert False


@pytest.mark.skip(reason="Required environment unavailable")
def test_skipped():
    assert False


@pytest.mark.xfail(reason="Known application defect")
def test_expected_failure():
    assert False


@pytest.mark.xfail(reason="Known application defect")
def test_unexpected_success():
    assert True


@pytest.mark.xfail(
    reason="API-142: User email update is not persisted",
    strict=True
)
def test_update_user_email_persistence():
    ...