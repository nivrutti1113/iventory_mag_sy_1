# Inventory_management_system
>>>>>>> 35d0aa25e4baa852405efb1be6c619f131c0a8db
# Inventory Management System

This is a comprehensive inventory management system built with Django REST Framework and React. It includes features for product management, supplier tracking, purchase and sales orders, and dashboard analytics.

## 🛠️ Tech Stack

### Backend (Django REST Framework)
- Python 3
- Django 6.0
- Django REST Framework
- JWT Authentication
- PostgreSQL (with SQLite for development)
- Django ORM
- Role-based access (Admin, Manager, Staff)

### Frontend (React)
- React 18 with functional components
- React Router
- Axios for API calls
- Context API for global state management
- Protected routes

## 📁 Project Structure

```
inventory_management_system/
├── inventory/                  # Main Django app
│   ├── models.py              # Database models
│   ├── views.py               # API views
│   ├── serializers.py         # Data serializers
│   ├── urls.py                # API routing
│   └── ...
├── inventory_backend/          # Django project settings
├── inventory_frontend/         # React frontend
├── Dockerfile                 # Backend Docker configuration
├── docker-compose.yml         # Multi-container Docker setup
├── requirements.txt           # Python dependencies
└── README.md                 # This file
```

## ✨ Features

### 🔐 User Authentication
- User registration and login
- JWT Token authentication
- Role-based access control (Admin, Manager, Staff)
- Password validation

### 📦 Inventory Management
- Full CRUD operations for products
- Product categorization
- SKU/Barcode tracking
- Low stock alerts
- Purchase price and selling price tracking

### 🚚 Suppliers Module
- Supplier management
- Contact information tracking
- GST number support
- Products supplied by each supplier

### 🧾 Orders Management
- Purchase orders
- Sales orders
- Stock level updates
- Invoice tracking

### 📊 Dashboard & Analytics
- Total products and suppliers
- Stock value calculations
- Sales and purchase tracking
- Profit calculations
- Low stock indicators
- Recent transactions

## 🚀 Getting Started

### Prerequisites
- Python 3.8+
- Node.js 14+
- PostgreSQL (optional, for production)
- Docker (optional, for containerized deployment)

### Local Development Setup

1. **Clone the repository:**
   ```bash
   git clone <repository-url>
   cd inventory_management_system
   ```

2. **Set up environment variables:**
   ```bash
   cp .env.example .env
   # Edit .env file with your settings
   ```

3. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run database migrations:**
   ```bash
   python manage.py migrate
   ```

5. **Create a superuser (optional):**
   ```bash
   python manage.py createsuperuser
   ```

6. **Install frontend dependencies:**
   ```bash
   cd inventory_frontend
   npm install
   cd ..
   ```

7. **Start the development servers:**
   
   Terminal 1 (Backend):
   ```bash
   python manage.py runserver
   ```
   
   Terminal 2 (Frontend):
   ```bash
   cd inventory_frontend
   npm start
   ```

8. **Access the application:**
   - Backend API: http://localhost:8000/api/
   - Frontend: http://localhost:3000
   - Admin panel: http://localhost:8000/admin/

### Docker Setup

1. **Build and run with Docker Compose:**
   ```bash
   docker-compose up --build
   ```

2. **Run migrations in Docker:**
   ```bash
   docker-compose exec backend python manage.py migrate
   ```

3. **Create superuser in Docker:**
   ```bash
   docker-compose exec backend python manage.py createsuperuser
   ```

## 📡 API Endpoints

### Authentication
- `POST /api/register/` - User registration
- `POST /api/login/` - User login
- `POST /api/token/` - Obtain JWT token
- `POST /api/token/refresh/` - Refresh JWT token
- `GET /api/profile/` - Get user profile

### Products
- `GET /api/products/` - List all products
- `POST /api/products/` - Create a new product
- `GET /api/products/{id}/` - Get a specific product
- `PUT /api/products/{id}/` - Update a product
- `DELETE /api/products/{id}/` - Delete a product
- `GET /api/products/low-stock/` - Get low stock products
- `GET /api/products/categories/` - Get product categories

### Suppliers
- `GET /api/suppliers/` - List all suppliers
- `POST /api/suppliers/` - Create a new supplier
- `GET /api/suppliers/{id}/` - Get a specific supplier
- `PUT /api/suppliers/{id}/` - Update a supplier
- `DELETE /api/suppliers/{id}/` - Delete a supplier
- `GET /api/suppliers/{id}/products/` - Get products for a supplier

### Purchases
- `GET /api/purchases/` - List all purchases
- `POST /api/purchases/` - Create a new purchase
- `GET /api/purchases/{id}/` - Get a specific purchase
- `PUT /api/purchases/{id}/` - Update a purchase
- `DELETE /api/purchases/{id}/` - Delete a purchase

### Sales
- `GET /api/sales/` - List all sales
- `POST /api/sales/` - Create a new sale
- `GET /api/sales/{id}/` - Get a specific sale
- `PUT /api/sales/{id}/` - Update a sale
- `DELETE /api/sales/{id}/` - Delete a sale

### Dashboard
- `GET /api/dashboard/` - Get dashboard statistics

## 🧪 Testing

### Backend Tests
```bash
python manage.py test
```

### Frontend Tests
```bash
cd inventory_frontend
npm test
```

## 🚢 Deployment

### Deploy to Heroku
1. Create a new Heroku app
2. Connect your GitHub repository
3. Set environment variables in Heroku dashboard
4. Add PostgreSQL addon
5. Deploy!

### Deploy with Docker
```bash
docker-compose up -d
```

## 📄 License

This project is licensed under the MIT License.
=======
# Inventory_management_system
>>>>>>> 35d0aa25e4baa852405efb1be6c619f131c0a8db
