# ShopFood - Online Food Delivery Platform

## Project Overview
ShopFood is a highly scalable online food delivery platform designed to connect customers with nearby restaurants and delivery partners. This project implements the core system design architecture, simulating a robust microservices approach to handle high concurrency, order tracking, and fault tolerance during peak traffic.

This repository serves as a System Design Exam Project, showcasing an understanding of microservices, database design, and real-time tracking architecture.

## Setup Instructions

### Prerequisites
- Python 3.9+
- pip (Python package installer)

### Installation
1. Clone this repository (or navigate to the project directory):
   ```bash
   cd ShopFood
   ```
2. Create a virtual environment (optional but recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```
3. Install the required dependencies:
   ```bash
   pip install fastapi uvicorn pydantic
   ```

## Dependencies
- `fastapi`: Web framework for building APIs.
- `uvicorn`: ASGI server for running FastAPI.
- `pydantic`: Data validation and settings management.

## Execution Steps
1. Navigate to the project root directory.
2. Run the application using Uvicorn:
   ```bash
   uvicorn src.main:app --reload
   ```
3. Open your browser and navigate to the interactive API documentation at:
   - Swagger UI: `http://127.0.0.1:8000/docs`
   - ReDoc: `http://127.0.0.1:8000/redoc`
4. You can interact with the API endpoints to simulate placing orders, fetching restaurants, and tracking order status.

## Additional Project Details
- The current Python implementation uses in-memory dictionaries as mock databases for demonstration purposes. In a real-world scenario, this would be connected to distributed databases like PostgreSQL and MongoDB.
- For a comprehensive overview of the architecture, database schemas, and design decisions, please refer to the `Project_Documentation.pdf` included in this repository.
