const express = require('express');
const path = require('path');
const axios = require('axios');
const bodyParser = require('body-parser');

const app = express();
const PORT = process.env.PORT || 3000;

// Middleware
app.use(bodyParser.urlencoded({ extended: true }));
app.use(bodyParser.json());
app.use(express.static('public'));

// Route to serve the main page
app.get('/', (req, res) => {
  res.sendFile(path.join(__dirname, 'public', 'index.html'));
});

// Route to handle form submission and forward to Flask backend
app.post('/submit', async (req, res) => {
  try {
    const flaskBackendUrl = process.env.FLASK_BACKEND_URL || 'http://backend:5000';
    
    // Forward the form data to Flask backend
    const response = await axios.post(`${flaskBackendUrl}/process`, req.body);
    
    // Send the response back to the client
    res.json(response.data);
  } catch (error) {
    console.error('Error forwarding to Flask backend:', error.message);
    res.status(500).json({ 
      error: 'Failed to process form data',
      message: error.message 
    });
  }
});

// Health check endpoint
app.get('/health', (req, res) => {
  res.json({ status: 'Frontend is running', timestamp: new Date().toISOString() });
});

app.listen(PORT, () => {
  console.log(`Frontend server running on port ${PORT}`);
});
