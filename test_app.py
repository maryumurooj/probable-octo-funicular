from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_crud():
    # Create
    response = client.post("/items/", json={"name": "Test Item", "description": "Test Desc", "price": 10.0})
    assert response.status_code == 201
    item = response.json()
    item_id = item["id"]

    # Read All
    response = client.get("/items/")
    assert response.status_code == 200
    assert len(response.json()) == 1

    # Read One
    response = client.get(f"/items/{item_id}")
    assert response.status_code == 200
    assert response.json()["name"] == "Test Item"

    # Update
    response = client.put(f"/items/{item_id}", json={"name": "Updated Item", "description": "Updated Desc", "price": 15.0})
    assert response.status_code == 200
    assert response.json()["name"] == "Updated Item"

    # Delete
    response = client.delete(f"/items/{item_id}")
    assert response.status_code == 204

    # Verify Deleted
    response = client.get(f"/items/{item_id}")
    assert response.status_code == 404

if __name__ == "__main__":
    try:
        test_crud()
        print("All tests passed successfully!")
    except Exception as e:
        print(f"Tests failed: {e}")
        exit(1)
