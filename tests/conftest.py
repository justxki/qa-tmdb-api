import pytest
from client.tmdb_client import TMDBClient
from pytest_socket import disable_socket, enable_socket
from unittest.mock import patch, MagicMock

@pytest.fixture
def tmdb():
    return TMDBClient()


@pytest.fixture
def temp_list(tmdb):
    response = tmdb.create_list("Test List", "A list to test my code.", "en")
    list_id = response.json()["list_id"]
    yield list_id
    tmdb.delete_list(list_id)

@pytest.fixture
def no_network():
    disable_socket()
    yield
    enable_socket()











@pytest.fixture
def build_mock():
    def _build(status, body):
        mock_response = MagicMock()
        mock_response.status_code = status
        mock_response.json.return_value = body
        return mock_response
    return _build

