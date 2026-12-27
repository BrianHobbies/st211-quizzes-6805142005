"""Setup and teardown with yield."""
import pytest


@pytest.fixture
def temp_file(tmp_path):
    path = tmp_path / "test_data.txt"
    path.write_text("test content")  # setup
    yield path
    path.unlink(missing_ok=True)     # teardown


class FakeDatabase:
    def __init__(self):
        self.connected = False


@pytest.fixture
def database():
    db = FakeDatabase()
    db.connected = True
    yield db
    db.connected = False


def test_file_exists(temp_file):
    assert temp_file.exists()


def test_file_content(temp_file):
    assert temp_file.read_text() == "test content"


def test_database_is_connected(database):
    assert database.connected is True
