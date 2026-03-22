#!/bin/bash

# Script to build and push Docker images to Docker Hub
# Usage: ./push-docker.sh [your-dockerhub-username]

if [ -z "$1" ]; then
    echo "Usage: $0 [your-dockerhub-username]"
    echo "Example: $0 johndoe"
    exit 1
fi

DOCKER_USERNAME=$1

echo "Building and pushing Docker images with username: $DOCKER_USERNAME"

# Build frontend image
echo "Building frontend image..."
docker build -t $DOCKER_USERNAME/express-frontend ./frontend

# Build backend image
echo "Building backend image..."
docker build -t $DOCKER_USERNAME/flask-backend ./backend

# Push frontend image
echo "Pushing frontend image..."
docker push $DOCKER_USERNAME/express-frontend

# Push backend image
echo "Pushing backend image..."
docker push $DOCKER_USERNAME/flask-backend

echo "All images pushed successfully!"
echo ""
echo "To use these images in your docker-compose.yml, update the image names:"
echo "frontend:"
echo "  image: $DOCKER_USERNAME/express-frontend"
echo "backend:"
echo "  image: $DOCKER_USERNAME/flask-backend"
