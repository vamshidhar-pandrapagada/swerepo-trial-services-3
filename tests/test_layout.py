from pathlib import Path


def test_services_exist():
    assert (Path(__file__).parents[1] / "services").is_dir()
