from fastapi import FastAPI, APIRouter, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional, Dict, Any
from datetime import datetime
import uvicorn
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Create the main app
app = FastAPI(
    title="OPPO Sales Trainer API",
    version="1.0.0",
    description="Test API for React Native connection"
)

# Create a router with the /api prefix
api_router = APIRouter(prefix="/api")

# Sample data for testing
sample_products = [
    {
        "id": "1",
        "name": "OPPO A5 4G",
        "category": "Entrada",
        "price_brl": 1399.00,
        "image_url": "https://www.oppo.com/content/dam/oppo/common/mkt/v2-2/a5-series-en/v2/specs/white-purple.png",
        "specs": [
            {"label": "Tela", "value": "6.67\" LCD IPS, 90Hz, HD+"},
            {"label": "Processador", "value": "Qualcomm Snapdragon 6s 4G Gen1"},
            {"label": "Bateria", "value": "6000mAh com carregamento 45W"},
        ],
        "created_at": datetime.utcnow().isoformat(),
        "updated_at": datetime.utcnow().isoformat()
    },
    {
        "id": "2",
        "name": "OPPO A60",
        "category": "Entrada",
        "price_brl": 1299.00,
        "image_url": "https://www.oppo.com/content/dam/oppo/common/mkt/v2-2/oppo-a60/product-image/860-720-specs.png",
        "specs": [
            {"label": "Tela", "value": "6.67\" LCD, 90Hz, HD+"},
            {"label": "Processador", "value": "Snapdragon 680"},
            {"label": "Armazenamento", "value": "256GB"},
        ],
        "created_at": datetime.utcnow().isoformat(),
        "updated_at": datetime.utcnow().isoformat()
    }
]

# Routes
@api_router.get("/")
async def api_root():
    return {"message": "OPPO Sales Trainer API", "version": "1.0.0"}

@api_router.get("/products")
async def get_products():
    """Get all products"""
    logger.info("GET /api/products called")
    return sample_products

@api_router.get("/products/{product_id}")
async def get_product(product_id: str):
    """Get a single product by ID"""
    logger.info(f"GET /api/products/{product_id} called")
    for product in sample_products:
        if product["id"] == product_id:
            return product
    raise HTTPException(status_code=404, detail="Product not found")

@api_router.post("/seed")
async def seed_database():
    """Seed database"""
    logger.info("POST /api/seed called")
    return {
        "message": "Database seeded successfully",
        "products_created": len(sample_products),
        "timestamp": datetime.utcnow().isoformat()
    }

@api_router.get("/test")
async def test_endpoint():
    """Test endpoint"""
    logger.info("GET /api/test called")
    return {
        "status": "ok",
        "message": "API is working correctly",
        "timestamp": datetime.utcnow().isoformat(),
        "endpoints": ["/api/products", "/api/seed", "/api/test", "/api/health"]
    }

@api_router.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "timestamp": datetime.utcnow().isoformat(),
        "service": "oppo-sales-trainer-test-api"
    }

# Include the router
app.include_router(api_router)

# CORS configuration - CRITICAL FOR REACT NATIVE
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Permite todas as origens durante o desenvolvimento
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    return {
        "message": "OPPO Sales Trainer API",
        "version": "1.0.0",
        "description": "Test API - No MongoDB required",
        "endpoints": {
            "api_root": "/api",
            "products": "/api/products",
            "health": "/api/health",
            "test": "/api/test",
            "seed": "/api/seed (POST)",
            "docs": "/docs"
        },
        "instructions": "This is a test server without MongoDB. Use /api/products to test connection."
    }

if __name__ == "__main__":
    # Run the server
    logger.info("Starting FastAPI server...")
    logger.info("Server will run on: http://0.0.0.0:8000")
    logger.info("Test endpoints:")
    logger.info("  http://localhost:8000/api/health")
    logger.info("  http://localhost:8000/api/products")
    logger.info("  http://localhost:8000/api/test")
    
    uvicorn.run(
        app,
        host="0.0.0.0",  # IMPORTANT: Use 0.0.0.0 to accept connections from other devices
        port=8000,
        reload=True,
        log_level="info"
    )