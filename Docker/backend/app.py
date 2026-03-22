from flask import Flask, request, jsonify
from flask_cors import CORS
import datetime
import uuid

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

# In-memory storage for form submissions (in production, use a database)
submissions = []

@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'Backend is running',
        'timestamp': datetime.datetime.utcnow().isoformat(),
        'service': 'Flask Backend'
    })

@app.route('/process', methods=['POST'])
def process_form():
    """Process form submission from Express frontend"""
    try:
        # Get form data
        data = request.get_json()
        
        if not data:
            return jsonify({
                'error': 'No data received',
                'message': 'Request body is empty'
            }), 400
        
        # Validate required fields
        required_fields = ['name', 'email', 'age', 'gender', 'country']
        missing_fields = [field for field in required_fields if field not in data or not data[field].strip()]
        
        if missing_fields:
            return jsonify({
                'error': 'Missing required fields',
                'missing_fields': missing_fields
            }), 400
        
        # Validate email format
        email = data['email'].strip()
        if '@' not in email or '.' not in email:
            return jsonify({
                'error': 'Invalid email format',
                'message': 'Please provide a valid email address'
            }), 400
        
        # Validate age
        try:
            age = int(data['age'])
            if age < 1 or age > 120:
                return jsonify({
                    'error': 'Invalid age',
                    'message': 'Age must be between 1 and 120'
                }), 400
        except ValueError:
            return jsonify({
                'error': 'Invalid age format',
                'message': 'Age must be a number'
            }), 400
        
        # Process the data
        submission = {
            'id': str(uuid.uuid4()),
            'timestamp': datetime.datetime.utcnow().isoformat(),
            'name': data['name'].strip(),
            'email': email,
            'age': age,
            'gender': data['gender'].strip(),
            'country': data['country'].strip(),
            'message': data.get('message', '').strip(),
            'status': 'processed'
        }
        
        # Store the submission
        submissions.append(submission)
        
        # Return success response
        return jsonify({
            'success': True,
            'message': 'Form submitted successfully',
            'submission_id': submission['id'],
            'processed_data': {
                'name': submission['name'],
                'email': submission['email'],
                'age': submission['age'],
                'gender': submission['gender'],
                'country': submission['country'],
                'message': submission['message'],
                'timestamp': submission['timestamp']
            }
        }), 200
        
    except Exception as e:
        return jsonify({
            'error': 'Internal server error',
            'message': f'An error occurred while processing your request: {str(e)}'
        }), 500

@app.route('/submissions', methods=['GET'])
def get_submissions():
    """Get all submitted forms (for testing/monitoring)"""
    return jsonify({
        'total_submissions': len(submissions),
        'submissions': submissions
    })

@app.route('/submissions/<submission_id>', methods=['GET'])
def get_submission(submission_id):
    """Get a specific submission by ID"""
    submission = next((sub for sub in submissions if sub['id'] == submission_id), None)
    
    if not submission:
        return jsonify({
            'error': 'Submission not found',
            'message': f'No submission with ID {submission_id}'
        }), 404
    
    return jsonify(submission)

@app.route('/stats', methods=['GET'])
def get_stats():
    """Get submission statistics"""
    if not submissions:
        return jsonify({
            'total_submissions': 0,
            'message': 'No submissions yet'
        })
    
    # Calculate some basic statistics
    countries = {}
    genders = {}
    age_groups = {'18-25': 0, '26-35': 0, '36-45': 0, '46-55': 0, '56+': 0}
    
    for sub in submissions:
        # Country stats
        country = sub['country']
        countries[country] = countries.get(country, 0) + 1
        
        # Gender stats
        gender = sub['gender']
        genders[gender] = genders.get(gender, 0) + 1
        
        # Age group stats
        age = sub['age']
        if age <= 25:
            age_groups['18-25'] += 1
        elif age <= 35:
            age_groups['26-35'] += 1
        elif age <= 45:
            age_groups['36-45'] += 1
        elif age <= 55:
            age_groups['46-55'] += 1
        else:
            age_groups['56+'] += 1
    
    return jsonify({
        'total_submissions': len(submissions),
        'countries': countries,
        'genders': genders,
        'age_groups': age_groups,
        'latest_submission': submissions[-1]['timestamp'] if submissions else None
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
