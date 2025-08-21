# CIS 216 Assignments

A comprehensive Django web application that houses all coding assignments from CIS 216. Built with modern web technologies including Django 5.x, Bootstrap 5, and Crispy Forms for a professional and responsive user interface.

## 🚀 Features

- **Modular Architecture**: Each assignment is implemented as a separate Django app
- **Modern UI**: Bootstrap 5 for responsive design and beautiful styling
- **Enhanced Forms**: Django forms with Bootstrap 5 styling
- **Navigation**: Dropdown navigation menu for easy access to all assignments
- **Scalable**: Easy to add new assignments as the course progresses
- **Docker Ready**: Full containerization support for consistent development and deployment

## 📋 Current Assignments

### 1. BMI Calculator
- **Description**: Calculate Body Mass Index using weight in pounds and height in feet/inches
- **Features**:
  - Imperial to metric unit conversion
  - BMI calculation with WHO standard categories
  - Detailed results with conversion breakdown
  - Educational information about BMI
- **Requirements Met**:
  - ✅ Accepts weight in pounds and height in feet/inches
  - ✅ Converts measurements to metric units
  - ✅ Calculates and displays BMI to one decimal place
  - ✅ Includes BMI category legend (underweight, normal, overweight, obesity)
  - ✅ Uses self-documenting variable names and constants
  - ✅ Comprehensive documentation and comments
  - ✅ Sources: WHO BMI standards and standard metric conversion factors

## 🛠️ Technology Stack

- **Backend**: Django 5.2.5
- **Frontend**: Bootstrap 5.3.2
- **Forms**: Django forms with Bootstrap 5 styling
- **Icons**: Bootstrap Icons
- **Database**: SQLite (development) / PostgreSQL (Docker)
- **Python**: 3.11+
- **Containerization**: Docker & Docker Compose

## 🐳 Docker Support

This project includes full Docker support for consistent development and deployment environments.

### Docker Files

- **`docker/Dockerfile`**: Production-ready Docker image configuration
- **`docker/Dockerfile.dev`**: Development Docker image with Django dev server
- **`compose.yml`**: Production multi-container setup with PostgreSQL database
- **`compose.dev.yml`**: Development multi-container setup with Django dev server
- **`.dockerignore`**: Excludes unnecessary files from Docker builds

### Docker Commands

#### Development Setup (Recommended for Local Development)

1. **Build and start development environment:**
   ```bash
   docker-compose -f compose.dev.yml up --build
   ```

2. **Start in detached mode:**
   ```bash
   docker-compose -f compose.dev.yml up -d --build
   ```

3. **Stop development services:**
   ```bash
   docker-compose -f compose.dev.yml down
   ```

4. **View development logs:**
   ```bash
   docker-compose -f compose.dev.yml logs -f
   ```

#### Production Setup

1. **Build and start production environment:**
   ```bash
   docker-compose up --build
   ```

2. **Start in detached mode:**
   ```bash
   docker-compose up -d --build
   ```

3. **Stop production services:**
   ```bash
   docker-compose down
   ```

#### Django Management Commands in Docker

Run Django commands inside the Docker container:

```bash
# Development environment
docker-compose -f compose.dev.yml exec web python manage.py migrate
docker-compose -f compose.dev.yml exec web python manage.py createsuperuser
docker-compose -f compose.dev.yml exec web python manage.py collectstatic
docker-compose -f compose.dev.yml exec web python manage.py shell
docker-compose -f compose.dev.yml exec web python manage.py test

# Production environment
docker-compose exec web python manage.py migrate
docker-compose exec web python manage.py createsuperuser
docker-compose exec web python manage.py collectstatic
docker-compose exec web python manage.py shell
docker-compose exec web python manage.py test
```

#### Individual Docker Commands

If you prefer to use Docker directly instead of Docker Compose:

1. **Build the development image:**
   ```bash
   docker build -f docker/Dockerfile.dev -t cis-216-assignments:dev .
   ```

2. **Build the production image:**
   ```bash
   docker build -f docker/Dockerfile -t cis-216-assignments:prod .
   ```

3. **Run development container:**
   ```bash
   docker run -p 8000:8000 -v $(pwd):/app cis-216-assignments:dev
   ```

4. **Run production container:**
   ```bash
   docker run -p 8000:8000 cis-216-assignments:prod
   ```

#### Database Operations

```bash
# Access PostgreSQL database (development)
docker-compose -f compose.dev.yml exec db psql -U cis_216_assignments -d cis_216_assignments

# Access PostgreSQL database (production)
docker-compose exec db psql -U cis_216_assignments -d cis_216_assignments

# Backup database
docker-compose -f compose.dev.yml exec db pg_dump -U cis_216_assignments -d cis_216_assignments > backup.sql

# Restore database
docker-compose -f compose.dev.yml exec -T db psql -U cis_216_assignments -d cis_216_assignments < backup.sql
```

#### Environment Variables

The project includes a `.env` file for Docker configuration. For development, you can create your own:

```bash
# Database Configuration
POSTGRES_DB=cis_216_assignments
POSTGRES_USER=cis_216_assignments
POSTGRES_PASSWORD=cis_216_assignments
POSTGRES_HOST=db
POSTGRES_PORT=5432

# Django Configuration
DJANGO_SETTINGS_MODULE=cis_216_assignments.settings
DJANGO_SECRET_KEY=your-secret-key-here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
```

## 🏗️ Project Structure

```
cis_216_assignments/
├── cis_216_assignments/          # Main project directory
│   ├── __init__.py
│   ├── settings.py              # Main settings file
│   ├── urls.py                  # Main URL configuration
│   ├── wsgi.py
│   └── asgi.py
├── bmi_calculator/              # BMI Calculator app
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── forms.py                 # BMI calculation form
│   ├── models.py
│   ├── tests.py
│   ├── urls.py                  # App URL configuration
│   ├── views.py                 # BMI calculation logic
│   └── templates/               # App-specific templates
│       └── bmi_calculator/
│           ├── calculate.html   # BMI calculation form
│           └── result.html      # BMI results display
├── templates/                   # Project-wide templates
│   ├── base.html               # Base template with navigation
│   └── home.html               # Home page
├── docker/                      # Docker configuration
│   ├── Dockerfile              # Production Docker image
│   └── Dockerfile.dev          # Development Docker image
├── compose.yml                  # Production Docker Compose
├── compose.dev.yml              # Development Docker Compose
├── manage.py                    # Django management script
├── requirements.txt             # Python dependencies
└── README.md                    # This file
```

## 🚀 Getting Started

### Prerequisites

- **For Virtual Environment Setup**: Python 3.11 or higher, pip
- **For Docker Setup**: Docker and Docker Compose installed and running

### 🚀 Quick Start (Recommended for New Users)

If you have Docker installed, you can get the project running in just one command:

```bash
# Clone the repository
git clone <repository-url>
cd cis_216_assignments

# Run the quick start script
./start.sh
```

This script will:
- ✅ Check if Docker is running
- ✅ Create a `.env` file if needed
- ✅ Build and start all services
- ✅ Run database migrations
- ✅ Provide you with the URLs and useful commands

### Option 1: Virtual Environment Setup (Recommended for Development)

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd cis_216_assignments
   ```

2. **Create and activate virtual environment**
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run database migrations**
   ```bash
   python manage.py migrate
   ```

5. **Start the development server**
   ```bash
   python manage.py runserver
   ```

6. **Open your browser**
   Navigate to `http://127.0.0.1:8000/`

### Option 2: Docker Development Setup (Recommended for Consistency)

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd cis_216_assignments
   ```

2. **Build and start with Docker Compose (development)**
   ```bash
   docker-compose -f compose.dev.yml up --build
   ```

3. **Apply migrations**
   ```bash
   docker-compose -f compose.dev.yml exec web python manage.py migrate
   ```

4. **Open your browser**
   Navigate to `http://localhost:8000/`

### Option 3: Docker Production Setup

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd cis_216_assignments
   ```

2. **Build and start with Docker Compose (production)**
   ```bash
   docker-compose up --build
   ```

3. **Apply migrations**
   ```bash
   docker-compose exec web python manage.py migrate
   ```

4. **Open your browser**
   Navigate to `http://localhost:8000/`

## 📱 Usage

### Home Page
- Overview of all available assignments
- Quick access to each assignment
- Project information and technology details

### BMI Calculator
1. Navigate to "Assignments" → "BMI Calculator" from the navigation menu
2. Enter your weight in pounds
3. Enter your height in feet and inches
4. Click "Calculate BMI" to see your results
5. View detailed conversion information and BMI category

### Navigation
- Use the dropdown menu in the top navigation to access different assignments
- Each assignment is clearly labeled and easily accessible
- Responsive design works on all device sizes

## 🔧 Adding New Assignments

To add a new assignment:

1. **Create a new Django app**
   ```bash
   python manage.py startapp assignment_name
   ```

2. **Add the app to INSTALLED_APPS** in `cis_216_assignments/settings.py`
   ```python
   INSTALLED_APPS = [
       # ... existing apps ...
       'assignment_name',
   ]
   ```

3. **Create app-specific templates** in `assignment_name/templates/assignment_name/`

4. **Add URL configuration** in `assignment_name/urls.py`

5. **Include app URLs** in the main `cis_216_assignments/urls.py`

6. **Add navigation link** in `templates/base.html`

## 🚀 Deployment

### Production Deployment with Docker

1. **Build production image:**
   ```bash
   docker build -f docker/Dockerfile -t cis-216-assignments:prod .
   ```

2. **Run with production settings:**
   ```bash
   docker run -d -p 8000:8000 \
     -e DJANGO_SETTINGS_MODULE=cis_216_assignments.settings \
     -e SECRET_KEY=your-production-secret-key \
     cis-216-assignments:prod
   ```

3. **With Docker Compose (production):**
   ```bash
   docker-compose up -d
   ```

### Environment-Specific Settings

The project currently uses a single settings configuration:
- **Development & Production**: `cis_216_assignments.settings`

## 📚 Assignment Requirements

Each assignment in this project follows the course requirements:

- **Documentation**: Comprehensive comments and docstrings
- **Naming Conventions**: Self-documenting variable and constant names
- **Code Quality**: Clean, readable, and maintainable code
- **User Interface**: Professional and intuitive user experience
- **Error Handling**: Proper validation and user feedback
- **Testing**: Ready for unit testing implementation

## 🌐 Sources and References

- **BMI Standards**: World Health Organization (WHO) BMI classifications
- **Unit Conversions**: Standard metric-imperial conversion factors
- **Django Documentation**: Official Django project documentation
- **Bootstrap 5**: Latest Bootstrap framework documentation
- **Docker Documentation**: Official Docker and Docker Compose guides

## 🤝 Contributing

This project is designed for educational purposes. Each assignment should:

- Meet all specified requirements
- Follow Python and Django best practices
- Include proper documentation and comments
- Provide a user-friendly interface
- Be easily maintainable and extensible

## 📄 License

This project is created for educational purposes as part of CIS 216 coursework.

## 🆘 Support

For issues or questions related to:
- **Django Setup**: Check Django documentation
- **Bootstrap Styling**: Refer to Bootstrap 5 documentation
- **Docker Issues**: Review Docker and Docker Compose documentation
- **Assignment Requirements**: Review course materials and requirements
- **Code Issues**: Check Python error messages and Django debug output

## 🔍 Troubleshooting

### Common Docker Issues

1. **Port already in use:**
   ```bash
   # Check what's using port 8000
   lsof -i :8000
   # Kill the process or change port in compose files
   ```

2. **Database connection issues:**
   ```bash
   # Restart database service (development)
   docker-compose -f compose.dev.yml restart db
   # Check database logs
   docker-compose -f compose.dev.yml logs db
   ```

3. **Permission issues:**
   ```bash
   # Fix file permissions
   sudo chown -R $USER:$USER .
   ```

4. **Build cache issues:**
   ```bash
   # Clear Docker build cache
   docker builder prune
   # Rebuild without cache
   docker-compose -f compose.dev.yml build --no-cache
   ```

5. **Settings module not found:**
   ```bash
   # Ensure .env file has correct DJANGO_SETTINGS_MODULE
   # Should be: DJANGO_SETTINGS_MODULE=cis_216_assignments.settings
   ```

### Virtual Environment Issues

1. **Package installation problems:**
   ```bash
   # Upgrade pip
   pip install --upgrade pip
   # Clear pip cache
   pip cache purge
   ```

2. **Django not found:**
   ```bash
   # Ensure virtual environment is activated
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   # Reinstall requirements
   pip install -r requirements.txt
   ```

---

**Built with ❤️ using Django, Bootstrap 5, and Docker**
