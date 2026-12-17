import ledge_rs


def test_version_matches_core() -> None:
    assert ledge_rs.__version__ == "0.0.1"
