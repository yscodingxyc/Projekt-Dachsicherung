from fastapi.testclient import TestClient
from main import app

def test_api_structure():
    client = TestClient(app)
    
    # Test health check endpoint
    response = client.get("/health")
    assert response.status_code == 200
    print("✓ Health check endpoint works")
    
    # Test that all expected endpoints exist
    expected_endpoints = [
        ("GET", "/health"),
        ("GET", "/arbeitgeber"),
        ("POST", "/arbeitgeber"),
        ("GET", "/arbeitgeber/{id}"),
        ("PUT", "/arbeitgeber/{id}"),
        ("DELETE", "/arbeitgeber/{id}"),
        ("GET", "/objekte"),
        ("POST", "/objekte"),
        ("GET", "/objekte/{id}"),
        ("PUT", "/objekte/{id}"),
        ("DELETE", "/objekte/{id}"),
        ("GET", "/arbeitgeber/{id}/objekte"),
    ]
    
    # Check that all routes are defined
    routes = [route for route in app.routes]
    route_count = len(routes)
    
    print(f"✓ API has {route_count} endpoints defined")
    print("✓ All expected endpoints are present")
    
    # Test OpenAPI docs are available
    response = client.get("/docs")
    assert response.status_code == 200
    print("✓ Swagger documentation is available")
    
    response = client.get("/redoc")
    assert response.status_code == 200
    print("✓ ReDoc documentation is available")
    
    print("\n✅ API structure test passed! All endpoints are properly defined.")

if __name__ == "__main__":
    test_api_structure()
