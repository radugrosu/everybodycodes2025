from pathlib import Path
import pytest


@pytest.fixture
def test_input(request: pytest.FixtureRequest) -> str:
    file = request.path.stem
    test: str = request.function.__name__  # pyright: ignore[reportAny]
    inputs = Path(f"data/{file}/{test}").read_text()
    return inputs
