import ast
import os

def count_api_endpoints():
    """Count and verify API endpoints in main.py"""
    with open('main.py', 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Parse the Python code
    tree = ast.parse(content)
    
    # Find all function definitions with FastAPI decorators
    endpoint_count = 0
    endpoints = []
    
    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef):
            # Check for FastAPI decorators
            for decorator in node.decorator_list:
                if isinstance(decorator, ast.Call):
                    if isinstance(decorator.func, ast.Attribute):
                        if decorator.func.attr in ['get', 'post', 'put', 'delete']:
                            endpoint_count += 1
                            # Extract path from decorator
                            if decorator.args:
                                path_arg = decorator.args[0]
                                if isinstance(path_arg, ast.Constant):
                                    path = path_arg.value
                                    endpoints.append(f"{decorator.func.attr.upper()} {path}")
                elif isinstance(decorator, ast.Attribute):
                    if decorator.attr in ['get', 'post', 'put', 'delete']:
                        endpoint_count += 1
    
    print(f"Total API endpoints found: {endpoint_count}")
    print("\nEndpoints:")
    for endpoint in sorted(endpoints):
        print(f"  {endpoint}")
    
    # Verify key endpoints exist
    expected_endpoints = [
        'GET /health',
        'GET /arbeitgeber',
        'POST /arbeitgeber',
        'GET /arbeitgeber/{arbeitgeber_id}',
        'PUT /arbeitgeber/{arbeitgeber_id}',
        'DELETE /arbeitgeber/{arbeitgeber_id}',
        'GET /objekte',
        'POST /objekte',
        'GET /objekte/{objekt_id}',
        'PUT /objekte/{objekt_id}',
        'DELETE /objekte/{objekt_id}',
        'GET /arbeitgeber/{arbeitgeber_id}/objekte'
    ]
    
    found_endpoints = [e for e in endpoints]
    missing_endpoints = []
    
    for expected in expected_endpoints:
        # Handle path variable differences
        if expected == 'GET /arbeitgeber/{arbeitgeber_id}':
            if not any('GET /arbeitgeber/{' in e for e in found_endpoints):
                missing_endpoints.append(expected)
        elif expected == 'PUT /arbeitgeber/{arbeitgeber_id}':
            if not any('PUT /arbeitgeber/{' in e for e in found_endpoints):
                missing_endpoints.append(expected)
        elif expected == 'DELETE /arbeitgeber/{arbeitgeber_id}':
            if not any('DELETE /arbeitgeber/{' in e for e in found_endpoints):
                missing_endpoints.append(expected)
        elif expected == 'GET /objekte/{objekt_id}':
            if not any('GET /objekte/{' in e for e in found_endpoints):
                missing_endpoints.append(expected)
        elif expected == 'PUT /objekte/{objekt_id}':
            if not any('PUT /objekte/{' in e for e in found_endpoints):
                missing_endpoints.append(expected)
        elif expected == 'DELETE /objekte/{objekt_id}':
            if not any('DELETE /objekte/{' in e for e in found_endpoints):
                missing_endpoints.append(expected)
        elif expected == 'GET /arbeitgeber/{arbeitgeber_id}/objekte':
            if not any('GET /arbeitgeber/{' in e and '/objekte' in e for e in found_endpoints):
                missing_endpoints.append(expected)
        else:
            if expected not in found_endpoints:
                missing_endpoints.append(expected)
    
    if missing_endpoints:
        print("\n❌ Missing endpoints:")
        for endpoint in missing_endpoints:
            print(f"  {endpoint}")
    else:
        print("\n✅ All expected endpoints are present!")
    
    return endpoint_count

if __name__ == "__main__":
    count_api_endpoints()
