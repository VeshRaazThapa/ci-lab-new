from fastapi.testclient import TestClient

from tool_library.main import create_app


def test_borrow_and_return():
    client = TestClient(create_app())
    assert client.get("/health").json() == {"status": "ok"}
    assert client.post("/loans/drill", json={"member": "ana"}).status_code == 201
    assert client.post("/loans/drill", json={"member": "ben"}).status_code == 409
    assert client.delete("/loans/drill").status_code == 204
    assert client.delete("/loans/drill").status_code == 409
