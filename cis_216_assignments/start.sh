#!/bin/bash

# CIS 216 Assignments - Quick Start Script
# This script helps you get the project running quickly

echo "🚀 Starting CIS 216 Assignments..."

# Check if Docker is running
if ! docker info > /dev/null 2>&1; then
    echo "❌ Docker is not running. Please start Docker and try again."
    exit 1
fi

# Check if .env file exists
if [ ! -f .env ]; then
    echo "📝 Creating .env file from template..."
    cat > .env << EOF
DJANGO_SETTINGS_MODULE=cis_216_assignments.settings
DJANGO_SECRET_KEY=dev-secret-key-change-in-production
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
POSTGRES_DB=cis_216_assignments
POSTGRES_USER=cis_216_assignments
POSTGRES_PASSWORD=cis_216_assignments
POSTGRES_HOST=db
POSTGRES_PORT=5432
EOF
    echo "✅ .env file created"
fi

echo "🐳 Starting development environment with Docker Compose..."
docker-compose -f compose.dev.yml up --build -d

echo "⏳ Waiting for services to start..."
sleep 10

echo "🗄️ Running database migrations..."
docker-compose -f compose.dev.yml exec web python manage.py migrate

echo "🎉 Setup complete!"
echo ""
echo "🌐 Your application is now running at: http://localhost:8000"
echo "📊 BMI Calculator: http://localhost:8000/bmi-calculator/"
echo ""
echo "📋 Useful commands:"
echo "  View logs: docker-compose -f compose.dev.yml logs -f"
echo "  Stop services: docker-compose -f compose.dev.yml down"
echo "  Restart: docker-compose -f compose.dev.yml restart"
echo ""
echo "🔧 To add new assignments, see the README.md file"
