# Edgar API - FastAPI Backend for C# Integration

A robust FastAPI backend designed for seamless integration with C# applications, featuring PostgreSQL database support and comprehensive CRUD operations.

## Features

- **Complete CRUD Operations**: Create, Read, Update, Delete for both Arbeitgeber and Objekte
- **Database Relationships**: Foreign key relationships between Arbeitgeber and Objekte
- **CORS Support**: Configured for C# client applications
- **Input Validation**: Pydantic schemas with email validation
- **Error Handling**: Comprehensive error responses with proper HTTP status codes
- **API Documentation**: Auto-generated OpenAPI/Swagger documentation
- **Health Check**: Endpoint for monitoring API status

## API Endpoints

### Arbeitgeber (Employers)
- `GET /arbeitgeber` - List all employers (with pagination)
- `GET /arbeitgeber/{id}` - Get employer by ID
- `POST /arbeitgeber` - Create new employer
- `PUT /arbeitgeber/{id}` - Update employer
- `DELETE /arbeitgeber/{id}` - Delete employer
- `GET /arbeitgeber/{id}/objekte` - Get all objects for an employer

### Objekte (Objects)
- `GET /objekte` - List all objects (with optional employer filtering)
- `GET /objekte/{id}` - Get object by ID
- `POST /objekte` - Create new object
- `PUT /objekte/{id}` - Update object
- `DELETE /objekte/{id}` - Delete object

### System
- `GET /health` - Health check endpoint
- `GET /docs` - Interactive API documentation (Swagger UI)
- `GET /redoc` - Alternative API documentation

## Database Schema

### Arbeitgeber Table
- `id` (Primary Key)
- `name` (Required, Indexed)
- `adresse` (Required)
- `plz` (Required)
- `ort` (Required)
- `email` (Required, Unique)
- `created_at` (Timestamp)
- `updated_at` (Timestamp)

### Objekte Table
- `id` (Primary Key)
- `name` (Required, Indexed)
- `beschreibung` (Optional)
- `arbeitgeber_id` (Foreign Key to Arbeitgeber)
- `created_at` (Timestamp)
- `updated_at` (Timestamp)

## Setup Instructions

### Prerequisites
- Python 3.8+
- PostgreSQL database (optional for testing)
- Git

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd apiforedgar
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   venv\Scripts\activate  # Windows
   # source venv/bin/activate  # Linux/Mac
   ```

3. **Install dependencies**
   ```bash
   cd backend
   pip install -r requirements.txt
   ```
   - If you encounter issues with psycopg2-binary, try:
   ```bash
   pip install psycopg2-binary --only-binary=all
   ```

4. **Configure environment**
   - Copy `dev.env` to `.env`
   - Update database connection string:
   ```
   DATABASE_URL=postgresql://username:password@localhost:5432/your_database_name
   ```
   - For testing without PostgreSQL, you can use SQLite by changing to:
   ```
   DATABASE_URL=sqlite:///./test.db
   ```

5. **Run the application**
   ```bash
   uvicorn main:app --reload --host 0.0.0.0 --port 8000
   ```

## C# Integration

### Base URL
```
http://localhost:8000
```

### Example C# HTTP Client Usage
```csharp
using System.Text.Json;
using System.Text;

var client = new HttpClient();
client.BaseAddress = new Uri("http://localhost:8000");

// Create Arbeitgeber
var arbeitgeber = new {
    name = "Test Company",
    adresse = "Test Street 123",
    plz = "12345",
    ort = "Test City",
    email = "test@company.com"
};

var json = JsonSerializer.Serialize(arbeitgeber);
var content = new StringContent(json, Encoding.UTF8, "application/json");
var response = await client.PostAsync("/arbeitgeber", content);
```

### Response Format
All responses follow consistent JSON format:
- **Success**: Returns the requested data or confirmation message
- **Error**: Returns `{"detail": "Error message", "error_code": "optional_code"}`

## Development

### Project Structure
```
backend/
├── main.py          # FastAPI application and endpoints
├── models.py        # SQLAlchemy database models
├── schemas.py       # Pydantic request/response schemas
├── database.py      # Database connection configuration
├── crud.py          # Database operations
└── requirements.txt # Python dependencies
```

### Running in Development
```bash
uvicorn main:app --reload --port 8000
```

### API Documentation
Visit `http://localhost:8000/docs` for interactive Swagger documentation.

## Production Considerations

1. **Security**: Configure CORS origins for production
2. **Authentication**: Consider adding JWT authentication
3. **Logging**: Implement structured logging
4. **Database**: Use connection pooling and migrations
5. **Environment**: Use proper environment variable management

## Error Handling

The API provides consistent error responses:
- `400 Bad Request`: Invalid input data
- `404 Not Found`: Resource not found
- `422 Unprocessable Entity`: Validation errors
- `500 Internal Server Error`: Server errors

## Support

For issues or questions, please check the API documentation at `/docs` or review the error messages returned by the API.
