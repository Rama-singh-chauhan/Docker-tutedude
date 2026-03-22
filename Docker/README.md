# Express Frontend + Flask Backend Application

A full-stack application with an Express.js frontend and Flask backend, containerized with Docker.

## Project Structure

```
├── frontend/
│   ├── app.js              # Express server
│   ├── package.json        # Node.js dependencies
│   ├── Dockerfile          # Frontend Docker configuration
│   └── public/
│       └── index.html      # Frontend form
├── backend/
│   ├── app.py              # Flask application
│   ├── requirements.txt    # Python dependencies
│   └── Dockerfile          # Backend Docker configuration
├── docker-compose.yml      # Docker Compose configuration
├── .gitignore             # Git ignore file
└── README.md              # This file
```

## Features

- **Frontend**: Express.js server serving a user registration form
- **Backend**: Flask API with form validation and data processing
- **Docker**: Containerized deployment with Docker Compose
- **CORS**: Cross-origin resource sharing enabled
- **Form Validation**: Client-side and server-side validation
- **API Endpoints**: RESTful API with health checks and statistics

## API Endpoints

### Frontend (Express)
- `GET /` - Serve the main form page
- `POST /submit` - Forward form data to Flask backend
- `GET /health` - Health check endpoint

### Backend (Flask)
- `POST /process` - Process form submission
- `GET /health` - Health check endpoint
- `GET /submissions` - Get all submissions
- `GET /submissions/<id>` - Get specific submission
- `GET /stats` - Get submission statistics

## Quick Start

### Using Docker Compose (Recommended)

1. Clone the repository:
```bash
git clone <repository-url>
cd <project-directory>
```

2. Run with Docker Compose:
```bash
docker-compose up --build
```

3. Access the application:
- Frontend: http://localhost:3000
- Backend: http://localhost:5001

### Manual Setup

#### Frontend Setup
```bash
cd frontend
npm install
npm start
```

#### Backend Setup
```bash
cd backend
pip install -r requirements.txt
python app.py
```

## Docker Images

### Build and Push to Docker Hub

1. Build frontend image:
```bash
docker build -t your-dockerhub-username/express-frontend ./frontend
```

2. Build backend image:
```bash
docker build -t your-dockerhub-username/flask-backend ./backend
```

3. Push to Docker Hub:
```bash
docker push your-dockerhub-username/express-frontend
docker push your-dockerhub-username/flask-backend
```

## Form Fields

The application processes the following form fields:
- Full Name (required)
- Email Address (required)
- Age (required, 1-120)
- Gender (required)
- Country (required)
- Additional Message (optional)

## Environment Variables

- `FLASK_BACKEND_URL` - URL of the Flask backend (default: http://backend:5000)
- `PORT` - Frontend port (default: 3000)
- `FLASK_ENV` - Flask environment (default: production)

## Development

To run in development mode:
```bash
# Frontend
cd frontend
npm run dev

# Backend
cd backend
export FLASK_ENV=development
python app.py
```

## License

ISC License
