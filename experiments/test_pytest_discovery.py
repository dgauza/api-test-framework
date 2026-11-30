def test_success():
    assert True


def verify_success():
    assert False


def success_test():
    assert False


class TestDiscovery:

    def test_inside_class(self):
        assert True


class Discovery:

    def test_inside_class(self):
        assert False