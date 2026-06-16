"""API 端到端测试（httpx AsyncClient + pytest-asyncio）。"""


async def _register(client, username="alice") -> str:
    r = await client.post("/users", json={"username": username})
    assert r.status_code == 201
    return r.json()["api_key"]


async def test_health(client):
    r = await client.get("/health")
    assert r.status_code == 200
    assert r.json() == {"status": "ok"}


async def test_register_returns_api_key(client):
    r = await client.post("/users", json={"username": "alice"})
    assert r.status_code == 201
    assert r.json()["api_key"].startswith("bm_")


async def test_list_empty_after_register(client):
    key = await _register(client)
    r = await client.get("/bookmarks", headers={"X-API-Key": key})
    assert r.status_code == 200
    assert r.json() == []


async def test_create_and_get_bookmark(client):
    key = await _register(client)
    h = {"X-API-Key": key}
    r = await client.post(
        "/bookmarks",
        json={"url": "https://fastapi.tiangolo.com", "title": "FastAPI"},
        headers=h,
    )
    assert r.status_code == 201
    bm = r.json()
    assert bm["title"] == "FastAPI"
    assert bm["url"].startswith("https://")

    r = await client.get(f"/bookmarks/{bm['id']}", headers=h)
    assert r.status_code == 200


async def test_invalid_url_rejected(client):
    key = await _register(client)
    r = await client.post(
        "/bookmarks",
        json={"url": "not-a-url", "title": "bad"},
        headers={"X-API-Key": key},
    )
    assert r.status_code == 422          # pydantic HttpUrl 校验失败


async def test_missing_key_is_unauthorized(client):
    r = await client.get("/bookmarks")
    assert r.status_code == 401


async def test_bad_key_is_unauthorized(client):
    r = await client.get("/bookmarks", headers={"X-API-Key": "bm_wrong"})
    assert r.status_code == 401


async def test_permission_isolation(client):
    key_a = await _register(client, "alice")
    key_b = await _register(client, "bob")

    bid = (
        await client.post(
            "/bookmarks",
            json={"url": "https://x.com", "title": "X"},
            headers={"X-API-Key": key_a},
        )
    ).json()["id"]

    # bob 看不到 alice 的书签（404，而非泄露存在性）
    r = await client.get(f"/bookmarks/{bid}", headers={"X-API-Key": key_b})
    assert r.status_code == 404
    # bob 自己的列表为空
    r = await client.get("/bookmarks", headers={"X-API-Key": key_b})
    assert r.json() == []


async def test_delete_bookmark(client):
    key = await _register(client)
    h = {"X-API-Key": key}
    bid = (
        await client.post(
            "/bookmarks", json={"url": "https://x.com", "title": "X"}, headers=h
        )
    ).json()["id"]
    r = await client.delete(f"/bookmarks/{bid}", headers=h)
    assert r.status_code == 204
    r = await client.get(f"/bookmarks/{bid}", headers=h)
    assert r.status_code == 404


async def test_duplicate_username_rejected(client):
    await client.post("/users", json={"username": "alice"})
    r = await client.post("/users", json={"username": "alice"})
    assert r.status_code == 400
