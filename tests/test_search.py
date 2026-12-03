import pytest


@pytest.mark.parametrize("path", ["/search/", "/search/api"])
def test_search_ignores_oversized_numeric_unit_filter(client, path):
    response = client.get(path, query_string={"unit": "9" * 5000})

    assert response.status_code == 200
