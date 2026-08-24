import pytest


class TestPosts:
    def test_get_all_posts(self, session, base_url):
        response = session.get(f"{base_url}/posts", timeout=15)

        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)
        assert len(data) == 100
        assert "userId" in data[0]
        assert "id" in data[0]
        assert "title" in data[0]
        assert "body" in data[0]
        assert data[0]["title"] != ""

    @pytest.mark.parametrize("post_id, user_id", [(1, 1), (50, 5), (100, 10)])
    def test_get_post_by_id(self, session, base_url, post_id, user_id):
        response = session.get(f"{base_url}/posts/{post_id}", timeout=15)

        assert response.status_code == 200
        data = response.json()
        assert set(data.keys()) >= {"userId", "id", "title", "body"}
        assert data["id"] == post_id
        assert data["userId"] == user_id
        assert data["title"]
        assert data["body"]

    @pytest.mark.parametrize("post_id", [0, 999, 9999])
    def test_get_missing_post(self, session, base_url, post_id):
        # jsonplaceholder отдаёт посты с id 1-100
        response = session.get(f"{base_url}/posts/{post_id}", timeout=15)

        assert response.status_code == 404
        assert response.json() == {}

    @pytest.mark.parametrize(
        "payload",
        [
            {"title": "foo", "body": "bar", "userId": 1},
            {"title": "hello", "body": "world", "userId": 2},
        ],
    )
    def test_create_post(self, session, base_url, payload):
        # api не сохраняет пост, проверяем только ответ
        response = session.post(f"{base_url}/posts", json=payload, timeout=15)

        assert response.status_code == 201
        data = response.json()
        assert "id" in data
        assert data["title"] == payload["title"]
        assert data["body"] == payload["body"]
        assert data["userId"] == payload["userId"]

    @pytest.mark.parametrize(
        "post_id, payload",
        [
            (1, {"title": "updated", "body": "new text", "userId": 1}),
            (2, {"title": "another", "body": "another text", "userId": 1}),
        ],
    )
    def test_update_post(self, session, base_url, post_id, payload):
        response = session.put(
            f"{base_url}/posts/{post_id}", json=payload, timeout=15
        )

        assert response.status_code == 200
        data = response.json()
        assert data["id"] == post_id
        assert data["title"] == payload["title"]
        assert data["body"] == payload["body"]
        assert data["userId"] == payload["userId"]

    @pytest.mark.parametrize("post_id", [1, 2])
    def test_delete_post(self, session, base_url, post_id):
        response = session.delete(f"{base_url}/posts/{post_id}", timeout=15)

        assert response.status_code == 200
        assert response.json() == {}
