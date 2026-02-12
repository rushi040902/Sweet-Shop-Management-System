# 🍬 Sweet Shop

A Django-based web application for managing and purchasing sweets online. This project provides a simple e-commerce platform where users can browse sweets, add them to a cart, and view their cart contents.

## Features

### Core Functionality
- **Sweet Catalog**: Browse a comprehensive list of sweets with detailed information including name, category, price, quantity, and high-quality images.
- **Shopping Cart Management**:
  - Add sweets to cart with quantity tracking.
  - Update cart items (increase, decrease, or remove quantities).
  - Real-time cart total calculation.
  - Session-based persistence for cart data across browser sessions.
- **User Interface**:
  - Clean, intuitive HTML templates for browsing and cart management.
  - Responsive design suitable for desktop and mobile devices.
  - AJAX-powered cart updates for seamless user experience without page reloads.

### Advanced Features
- **Image Management**: Upload and display multiple images per sweet using Django's media handling.
- **Admin Panel**: Full Django admin interface for managing sweets, categories, and user accounts.
- **Sample Data Loading**: Custom management command to populate the database with sample sweets and images for development and testing.
- **Database Integration**: Robust MySQL database setup with proper migrations and model relationships.

### Technical Highlights
- **Session Management**: Secure cart storage using Django sessions.
- **Error Handling**: Graceful handling of invalid requests and missing items.
- **Scalable Architecture**: Modular Django app structure with separate apps for accounts and sweets management.

## Tech Stack

### Backend Framework
- **Django 5.2.6**: High-level Python web framework for rapid development and clean, pragmatic design.
  - **Django REST Framework**: Powerful and flexible toolkit for building Web APIs.
  - **Django ORM**: Object-relational mapping for database interactions.
  - **Django Admin**: Built-in admin interface for content management.

### Database
- **MySQL**: Relational database management system for data storage and retrieval.
  - **MySQL Connector/Python**: Python driver for MySQL database connectivity.

### Frontend
- **HTML5**: Markup language for structuring web content.
- **CSS3**: Styling language for visual presentation.
- **Django Templates**: Template engine for rendering dynamic HTML pages.
- **JavaScript (AJAX)**: For asynchronous updates and enhanced user interactions.

### Media and File Handling
- **Pillow (PIL)**: Python Imaging Library for image processing and manipulation.
- **Django Media Files**: Built-in support for user-uploaded files and images.

### Development Tools
- **Python 3.x**: Programming language for backend logic.
- **Pip**: Package installer for Python dependencies.
- **Virtualenv**: Tool for creating isolated Python environments.
- **Git**: Version control system for source code management.

### Deployment and Infrastructure
- **WSGI/ASGI**: Web Server Gateway Interface for deploying Django applications.
- **MySQL Server**: Database server for production data storage.

## Installation

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd sweet_shop
   ```

2. **Create a virtual environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install django djangorestframework mysqlclient pillow
   ```

4. **Set up the database**:
   - Ensure MySQL is installed and running.
   - Create a database named `sweetshop_db`.
   - Update database credentials in `sweet_shop/settings.py` if necessary.

5. **Run migrations**:
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

6. **Create a superuser** (optional, for admin access):
   ```bash
   python manage.py createsuperuser
   ```

7. **Load sample data** (optional):
   - Add sample sweets and images using the management command:
     ```bash
     python manage.py add_sample_images
     ```

## Usage

1. **Start the development server**:
   ```bash
   python manage.py runserver
   ```

2. **Access the application**:
   - Open your browser and go to `http://127.0.0.1:8000/`
   - Browse sweets on the main page.
   - Add items to cart and view cart details.

3. **Admin Panel**:
   - Access at `http://127.0.0.1:8000/admin/` (if superuser created).
   - Manage sweets, categories, and other data.

## Project Structure

```
sweet_shop/
├── accounts/          # User authentication app
├── sweets/            # Main sweets app
│   ├── models.py      # Sweet model
│   ├── views.py       # Views for sweets and cart
│   ├── urls.py        # URL patterns
│   └── management/    # Custom management commands
├── sweet_shop/        # Project settings
├── templates/         # HTML templates
├── media/             # Uploaded images
├── static/            # Static files (CSS, JS)
└── db.sqlite3         # Database file
```

## API Endpoints

- `GET /` - View all sweets
- `POST /add-to-cart/<sweet_id>/` - Add sweet to cart
- `GET /cart/` - View cart contents
- `POST /update-cart/<sweet_id>/` - Update cart item

## Contributing

1. Fork the repository.
2. Create a feature branch.
3. Make your changes and test thoroughly.
4. Submit a pull request.

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Support

For questions or issues, please open an issue on the GitHub repository.
