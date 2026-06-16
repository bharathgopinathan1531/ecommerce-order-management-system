# E-Commerce Order Management System

## Project Overview

The E-Commerce Order Management System is a FastAPI-based backend application designed to manage customers, products, orders, shipments, and authentication. The system provides secure JWT authentication, role-based authorization, order processing, shipment tracking, database migrations, background email notifications, and production-ready enhancements.

---

## Features

### Authentication & Authorization
- User Registration
- User Login
- JWT Authentication
- Role-Based Access Control
  - Admin
  - Customer

### Customer Management
- Create Customer
- Get All Customers
- View Customer Orders

### Product Management
- Create Product
- Get Products
- Update Product
- Product Stock Management

### Order Management
- Create Order
- Get All Orders
- Get Order By ID
- Automatic Total Amount Calculation
- Stock Validation

### Shipment Management
- Create Shipment
- Update Shipment Status
- Get Shipment Details

### Background Tasks
- Order Confirmation Email
- Shipment Notification Email

### Database
- SQLAlchemy ORM
- SQLite Database
- Alembic Migrations

### Production Enhancements
- Logging
- CORS Middleware
- Environment Variables (.env)
- Docker Support
- API Versioning (/api/v1)
- Pytest Unit Testing

---

## Tech Stack

- Python 3.13
- FastAPI
- SQLAlchemy
- Pydantic
- SQLite
- Alembic
- JWT Authentication
- Pytest
- Docker

---

## Project Structure

```text
E-COMMERCE_ORDER_MANAGEMENT_SYSTEM
│
├── app
│   ├── models
│   │   ├── customer.py
│   │   ├── order.py
│   │   ├── product.py
│   │   ├── shipment.py
│   │   └── user.py
│   │
│   ├── routes
│   │   ├── auth.py
│   │   ├── customer.py
│   │   ├── products.py
│   │   ├── orders.py
│   │   └── shipment.py
│   │
│   ├── schemas
│   │   ├── auth.py
│   │   ├── customer.py
│   │   ├── order.py
│   │   ├── product.py
│   │   └── shipment.py
│   │
│   ├── services
│   │   ├── auth_service.py
│   │   ├── order_service.py
│   │   ├── shipment_service.py
│   │   └── email_service.py
│   │
│   ├── utils
│   │   ├── jwt_handler.py
│   │   └── roles.py
│   │
│   ├── database.py
│   ├── config.py
│   ├── logging_config.py
│   ├── __init__.py
│   └── main.py
│
├── migrations
│   ├── versions
│   ├── env.py
│   ├── README
│   └── script.py.mako
│
├── tests
│   ├── __init__.py
│   └── test_main.py
│
├── screenshots
│
├── .env
├── alembic.ini
├── Dockerfile
├── requirements.txt
├── schema.sql
├── ecommerce.db
└── README.md
```

---

## Installation

### Clone Repository

```bash
git clone <repository-url>
cd E-commerce_order_management_system
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

Linux/Mac:

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env` file:

```env
SECRET_KEY=mysecretkey
ALGORITHM=HS256
DATABASE_URL=sqlite:///./ecommerce.db
```

---

## Run Application

```bash
uvicorn app.main:app --reload
```

Application URL:

```text
http://127.0.0.1:8000
```

Swagger Documentation:

```text
http://127.0.0.1:8000/docs
```

---

## Database Migration

### Create Migration

```bash
alembic revision --autogenerate -m "initial migration"
```

### Apply Migration

```bash
alembic upgrade head
```

---

## API Versioning

All APIs are available under:

```text
/api/v1
```

Examples:

```text
/api/v1/auth/register
/api/v1/products
/api/v1/orders
/api/v1/shipments
/api/v1/customers
```

---

## Running Tests

```bash
pytest
```

Result:

```text
3 passed
```

---

## Docker Support

### Build Image

```bash
docker build -t ecommerce-app .
```

### Run Container

```bash
docker run -p 8000:8000 ecommerce-app
```

---

## Performance Optimizations

- Database Indexing
- Optimized Queries
- SQLAlchemy joinedload()
- Reduced N+1 Query Problems

---

## Security Features

- JWT Authentication
- Password Hashing
- Role-Based Access Control
- Protected Endpoints

---

## Screenshots

Add screenshots in the `screenshots` folder:

- Swagger UI
- JWT Authentication
- Pytest Results
- Alembic Migration
- Docker Build
- Project Structure

---

## Submission Checklist

- [x] GitHub Repository
- [x] README.md
- [x] schema.sql
- [x] Postman Collection
- [x] JWT Authentication
- [x] Alembic Migration
- [x] Dockerfile
- [x] Logging
- [x] CORS
- [x] .env Configuration
- [x] API Versioning
- [x] Pytest (3 Passed)

---

## Author

**Bharath G**

Backend Developer | FastAPI | Python | SQLAlchemy