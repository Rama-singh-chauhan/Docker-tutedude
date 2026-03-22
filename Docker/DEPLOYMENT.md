# Deployment Guide

## Quick Deployment with Docker Hub Images

Your Docker images have been successfully pushed to Docker Hub:
- Frontend: `8448673738/express-frontend:latest`
- Backend: `8448673738/flask-backend:latest`

### Option 1: Use Production Docker Compose (Recommended)

```bash
# Deploy using Docker Hub images
docker-compose -f docker-compose-production.yml up -d

# Access the application
# Frontend: http://localhost:3000
# Backend: http://localhost:5001
```

### Option 2: Build Locally

```bash
# Build and run locally
docker-compose up --build -d
```

### Option 3: Manual Docker Commands

```bash
# Pull images from Docker Hub
docker pull 8448673738/express-frontend:latest
docker pull 8448673738/flask-backend:latest

# Create network
docker network create app-network

# Run backend
docker run -d --name flask-backend \
  --network app-network \
  -p 5001:5000 \
  8448673738/flask-backend:latest

# Run frontend
docker run -d --name express-frontend \
  --network app-network \
  -p 3000:3000 \
  -e FLASK_BACKEND_URL=http://backend:5000 \
  8448673738/express-frontend:latest
```

## GitHub Repository Setup

1. Create a GitHub repository at https://github.com/new
2. Add remote and push:
```bash
git remote add origin https://github.com/YOUR_USERNAME/REPO_NAME.git
git push -u origin main
```

## Testing the Deployment

1. **Health Checks:**
```bash
curl http://localhost:3000/health
curl http://localhost:5001/health
```

2. **Form Submission Test:**
```bash
curl -X POST http://localhost:3000/submit \
  -H "Content-Type: application/json" \
  -d '{"name":"Test User","email":"test@example.com","age":"25","gender":"male","country":"USA","message":"Test message"}'
```

3. **View Statistics:**
```bash
curl http://localhost:5001/stats
```

## Environment Variables

- `FLASK_BACKEND_URL`: URL of the Flask backend (default: http://backend:5000)
- `PORT`: Frontend port (default: 3000)
- `FLASK_ENV`: Flask environment (default: production)

## Cleanup

```bash
# Stop and remove containers
docker-compose -f docker-compose-production.yml down

# Remove images (optional)
docker rmi 8448673738/express-frontend:latest
docker rmi 8448673738/flask-backend:latest
```

## Production Considerations

- Use environment-specific configurations
- Set up proper logging and monitoring
- Consider using a reverse proxy (nginx)
- Implement proper secrets management
- Set up SSL/TLS certificates
- Configure backup strategies
