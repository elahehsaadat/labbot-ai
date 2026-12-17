"""Basic installation smoke test."""


def test_package_import():
    import labbot

    assert labbot.__name__ == "labbot"
