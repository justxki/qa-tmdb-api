# qa-tmdb-api

[![Tests](https://github.com/justxki/qa-tmdb-api/actions/workflows/tests.yml/badge.svg)](https://github.com/justxki/qa-tmdb-api/actions/workflows/tests.yml)

QA automation suite for [TMDB's public API](https://developer.themoviedb.org/reference/intro/getting-started) using pytest and requests. Covers list CRUD operations, auth flow, movie details, and negative cases — with both live integration tests and mocked unit tests that run in GitHub Actions CI on every push.

## Setup

#### 1. Clone the repo and cd into it:

```bash
git clone https://github.com/justxki/qa-tmdb-api.git
cd qa-tmdb-api
```

#### 2. Create and activate a virtual environment:

Windows:

```bash
python -m venv .venv
.venv\Scripts\activate
```

Mac/Linux:

```bash
python -m venv .venv
source .venv/bin/activate
```

#### 3. Install dependencies:

```bash
pip install -r requirements.txt
```

#### 4. Create a `.env` file in the project root with your TMDB credentials:

```env
TMDB_TOKEN=your_v4_read_access_token_here
TMDB_SESSION_ID=your_session_id_here
```

- Get your v4 Read Access Token from [TMDB API settings](https://www.themoviedb.org/settings/api).
- To get your session_id, run `python get_session_id.py` — it will print a URL to approve in browser, then hand back a session_id to paste into `.env`.

> Credentials are only needed for the live tests. The mocked tests run without a `.env` file or network access.

## Running tests

From the project root:

```bash
pytest                                       # run all tests
pytest -v                                    # verbose output
pytest -m mocked -v                          # mocked tests only (no credentials or network needed)
pytest tests/test_tmdb.py::test_create_list  # single test
```

## Test approach

The suite has two layers:

- **Live tests** (`tests/test_tmdb.py`) hit the real TMDB API to verify actual behavior end to end. Fixtures create and clean up temporary lists so tests don't leave data behind.
- **Mocked tests** (`tests/test_get_list_mocked.py`) use `unittest.mock.patch` and `MagicMock` to replace `requests` calls with fake responses. These verify the client correctly handles success and error responses (200, 201, 401, 404) without depending on the network or credentials.

Mocked tests are tagged with a registered `@pytest.mark.mocked` marker (see `pytest.ini`). They also use [pytest-socket](https://github.com/miketheman/pytest-socket) through a `no_network` fixture, so any accidental real network call fails loudly instead of silently hitting the live API.

## Continuous integration

GitHub Actions (`.github/workflows/tests.yml`) runs on every push and pull request:

1. Sets up Python 3.14 on a fresh Ubuntu runner
2. Installs `requirements.txt`
3. Runs `pytest -m mocked -v`

Only the mocked tests run in CI, since the live tests require TMDB credentials.

## Project structure

```
qa-tmdb-api/
├── .github/
│   └── workflows/
│       └── tests.yml          # GitHub Actions CI workflow
├── client/
│   └── tmdb_client.py         # TMDBClient — wraps requests to TMDB endpoints
├── tests/
│   ├── conftest.py            # shared fixtures (tmdb client, temp_list, no_network, mock builder)
│   ├── test_tmdb.py           # live integration tests
│   └── test_get_list_mocked.py  # mocked unit tests
├── config.py                  # env vars, headers, URIs
├── get_session_id.py          # one-time script to generate session_id
├── pytest.ini                 # registers the `mocked` marker
├── requirements.txt
└── .env                       # credentials (gitignored)
```

## Coverage

**Live tests**

- Create a new request token
- Create a new list
- Create a new list without language provided
- Get a list
- Delete a list
- Clear a list
- Add a movie to a list
- Remove a movie from a list
- Get movie details
- Get a list that does not exist (negative)
- Use a bad request token for v3 session (negative)

**Mocked tests**

- Get a list (200)
- Create a list (201)
- Clear a list
- Get a list that does not exist (404)
- Bad request token for v3 session (401)
- Get movie details (200)
- Create a list using a factory fixture for building mock responses

## API quirks documented during testing

- `POST /list` requires `name`, `description`, `language` keys in payload (missing → 400), but does NOT validate their values (empty string `""` and `null` are accepted → 200).
- `POST /list/{id}/add_item` accepts `media_id` as string OR int despite docs specifying int.
- Delete list `status_message` wording differs from docs ("was deleted successfully" vs docs' "The item/record was deleted successfully").
