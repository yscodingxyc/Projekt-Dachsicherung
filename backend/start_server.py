import os
import sys
from dotenv import load_dotenv

# Load environment variables
dotenv_path = os.path.join(os.path.dirname(__file__), '..', '.env')
if os.path.exists(dotenv_path):
    load_dotenv(dotenv_path)

# Set default database URL if not provided
if not os.getenv('DATABASE_URL'):
    os.environ['DATABASE_URL'] = 'sqlite:///./edgar.db'

if __name__ == "__main__":
    try:
        import uvicorn
        print("🚀 Starting Edgar API Server...")
        print("📄 API Documentation will be available at http://localhost:8000/docs")
        print("🔍 Health check endpoint at http://localhost:8000/health")
        print("")
        uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
    except ImportError:
        print("❌ Error: uvicorn not found. Please install dependencies with:")
        print("   pip install -r requirements.txt")
        sys.exit(1)
    except Exception as e:
        print(f"❌ Error starting server: {e}")
        print("\n🔧 Troubleshooting tips:")
        print("   1. Make sure all dependencies are installed")
        print("   2. Check that the database URL is correctly configured in .env")
        print("   3. For PostgreSQL, ensure the database server is running")
        sys.exit(1)
