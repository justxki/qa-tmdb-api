from unittest.mock import patch, MagicMock
from client.tmdb_client import TMDBClient
import pytest

@pytest.mark.mocked
def test_get_list_mocked():
    # 1. Build a fake response object
    mock_response = MagicMock()
    mock_response.status_code = 200
    mock_response.json.return_value = {
        "iso_639_1": "en",
        "name": "Test List",
        "description": "A list to test my code.",
        "items": [],
    }

    # 2. Patch requests.get inside the client — while this block runs,
    #    any call to requests.get from tmdb_client returns our fake
    with patch("client.tmdb_client.requests.get", return_value=mock_response):
        tmdb = TMDBClient()
        response = tmdb.get_list("fake_id_doesnt_matter")

        # 3. Same assertions as your real test
        assert response.status_code == 200
        assert response.json()["iso_639_1"] == "en"
        assert "name" in response.json()

@pytest.mark.mocked
def test_create_list_mocked(tmdb):
    mock_response = MagicMock()
    mock_response.status_code = 201
    mock_response.json.return_value = {
        "success": True,
        "status_code": 21,
        "status_message": "The item/record was updated successfully.",
        "list_id": 10000
    }

    with patch("client.tmdb_client.requests.post", return_value=mock_response):
        response = tmdb.create_list("Mock Test List", "A list to test my code.", "en")
        assert response.status_code == 201
        assert response.json()["success"] is True
        assert response.json()["list_id"] > 0


@pytest.mark.mocked
def test_clear_list_mocked(tmdb):
    mock_response = MagicMock()
    mock_response.status_code = 201
    mock_response.json.return_value = {
        "status_code": 12,
        "status_message": "The item/record was updated successfully."
    }

    with patch("client.tmdb_client.requests.post", return_value=mock_response):
        response = tmdb.clear_list("test name")
        assert response.status_code == 201
        assert "updated successfully" in response.json()["status_message"]


@pytest.mark.mocked
def test_get_nonexistent_list(tmdb):
    mock_response = MagicMock()
    mock_response.status_code = 404
    mock_response.json.return_value = {
        "success": False,
        "status_code": 6,
        "status_message": "Invalid id: The pre-requisite id is invalid or not found."
    }

    with patch("client.tmdb_client.requests.get", return_value=mock_response):
        response = tmdb.get_list("Nonexistent list")
        assert response.status_code == 404
        assert "id is invalid or not found" in response.json()["status_message"]



@pytest.mark.mocked
def test_v3_bad_request_token(tmdb, no_network):
    mock_response = MagicMock()
    mock_response.status_code = 401
    mock_response.json.return_value = {
        "status_code": 7,
        "status_message": "Invalid API key: You must be granted a valid key.",
        "success": False
    }

    with patch("client.tmdb_client.requests.get", return_value=mock_response):
        response = tmdb.create_new_req_token()
        assert response.status_code == 401
        assert "Invalid API key" in response.json()["status_message"]



@pytest.mark.mocked
def test_create_list_mocked_fixture(tmdb, build_mock):
    body = {
        "success": True,
        "status_code": 21,
        "status_message": "The item/record was updated successfully.",
        "list_id": 10000
    }
    status = 201
    mock_response = build_mock(status, body)
    with patch("client.tmdb_client.requests.post", return_value=mock_response):
        response = tmdb.create_list("Mock Test List", "A list to test my code.", "en")
        assert response.status_code == 201
        assert response.json()["success"] is True
        assert response.json()["list_id"] > 0





























@pytest.mark.mocked
def test_2get_list_mocked():
    mock_response = MagicMock()
    mock_response.status_code = 200
    mock_response.json.return_value = {
        "iso_639_1": "en",
        "name": "Test List",
        "description": "A list to test my code.",
        "items": [],
    }

    with patch("client.tmdb_client.requests.get", return_value=mock_response):
        tmdb = TMDBClient()
        response = tmdb.get_list("fake_id_doesnt_matter")

        assert response.status_code == 200
        assert response.json()["iso_639_1"] == "en"
        assert "name" in response.json()
















@pytest.mark.mocked
def test_MOCK_get_movie_details(tmdb, no_network):
    mock_response = MagicMock()
    mock_response.status_code = 200
    mock_response.json.return_value = {
        "id": 550,
        "title": "Fight Club"
    }

    with patch("client.tmdb_client.requests.get", return_value=mock_response):
        response = tmdb.get_movie_details(550)
        assert response.json()["title"] == "Fight Club"
        assert response.status_code == 200