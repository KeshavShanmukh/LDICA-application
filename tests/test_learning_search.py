def test_lesson_search_limits_query_length(client):
    query = "x" * 101
    expected_query = query[:100]

    response = client.get("/learn/", query_string={"q": query})
    body = response.get_data(as_text=True)

    assert response.status_code == 200
    assert f'value="{expected_query}"' in body
    assert f'value="{query}"' not in body
