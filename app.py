# Import compatibility fixes first
import compatibility

from flask import Flask, render_template, request, jsonify, redirect, url_for
from flask_cors import CORS
import os
import json
from datetime import datetime
from tracker import WebTracker
from email_sender import EmailSender

app = Flask(__name__)
CORS(app)

# Initialize tracker and email sender
tracker = WebTracker()
email_sender = EmailSender()

# Data storage (in production, use a proper database)
TRACKING_DATA_FILE = 'tracking_data.json'

def load_tracking_data():
    """Load tracking data from file"""
    if os.path.exists(TRACKING_DATA_FILE):
        with open(TRACKING_DATA_FILE, 'r') as f:
            return json.load(f)
    return {'phrases': [], 'results': {}}

def save_tracking_data(data):
    """Save tracking data to file"""
    with open(TRACKING_DATA_FILE, 'w') as f:
        json.dump(data, f, indent=2)

@app.route('/')
def index():
    """Main page with phrase input form"""
    return render_template('index.html')

@app.route('/add_phrase', methods=['POST'])
def add_phrase():
    """Add a new phrase to track"""
    data = request.get_json()
    phrase = data.get('phrase', '').strip()
    email = data.get('email', '').strip()
    
    if not phrase or not email:
        return jsonify({'error': 'Phrase and email are required'}), 400
    
    tracking_data = load_tracking_data()
    
    # Check if phrase already exists
    for entry in tracking_data['phrases']:
        if entry['phrase'].lower() == phrase.lower():
            return jsonify({'error': 'Phrase already being tracked'}), 400
    
    # Add new phrase
    new_entry = {
        'phrase': phrase,
        'email': email,
        'added_date': datetime.now().isoformat(),
        'active': True
    }
    
    tracking_data['phrases'].append(new_entry)
    save_tracking_data(tracking_data)
    
    return jsonify({'message': f'Phrase "{phrase}" added successfully'})

@app.route('/phrases')
def get_phrases():
    """Get all tracked phrases"""
    tracking_data = load_tracking_data()
    return jsonify(tracking_data['phrases'])

@app.route('/toggle_phrase', methods=['POST'])
def toggle_phrase():
    """Toggle phrase tracking on/off"""
    data = request.get_json()
    phrase = data.get('phrase', '').strip()
    
    tracking_data = load_tracking_data()
    
    for entry in tracking_data['phrases']:
        if entry['phrase'].lower() == phrase.lower():
            entry['active'] = not entry.get('active', True)
            save_tracking_data(tracking_data)
            return jsonify({'message': f'Phrase "{phrase}" {"activated" if entry["active"] else "deactivated"}'})
    
    return jsonify({'error': 'Phrase not found'}), 404

@app.route('/delete_phrase', methods=['POST'])
def delete_phrase():
    """Delete a tracked phrase"""
    data = request.get_json()
    phrase = data.get('phrase', '').strip()
    
    tracking_data = load_tracking_data()
    
    tracking_data['phrases'] = [entry for entry in tracking_data['phrases'] 
                               if entry['phrase'].lower() != phrase.lower()]
    save_tracking_data(tracking_data)
    
    return jsonify({'message': f'Phrase "{phrase}" deleted successfully'})

@app.route('/manual_track', methods=['POST'])
def manual_track():
    """Manually trigger tracking for a phrase"""
    data = request.get_json()
    phrase = data.get('phrase', '').strip()
    
    if not phrase:
        return jsonify({'error': 'Phrase is required'}), 400
    
    try:
        results = tracker.search_phrase(phrase)
        return jsonify({
            'message': f'Found {len(results)} articles for "{phrase}"',
            'results': results
        })
    except Exception as e:
        return jsonify({'error': f'Tracking failed: {str(e)}'}), 500

@app.route('/results/<phrase>')
def get_results(phrase):
    """Get tracking results for a specific phrase"""
    tracking_data = load_tracking_data()
    results = tracking_data['results'].get(phrase, [])
    return jsonify(results)

@app.route('/test_email', methods=['POST'])
def test_email():
    """Test email configuration"""
    try:
        success, message = email_sender.test_email_connection()
        if success:
            return jsonify({'message': message})
        else:
            return jsonify({'error': message}), 400
    except Exception as e:
        return jsonify({'error': f'Email test failed: {str(e)}'}), 500

@app.route('/run_manual_tracking', methods=['POST'])
def run_manual_tracking():
    """Run manual tracking for all active phrases"""
    try:
        from scheduler import TrackingScheduler
        scheduler = TrackingScheduler()
        scheduler.run_manual_tracking()
        return jsonify({'message': 'Manual tracking completed successfully'})
    except Exception as e:
        return jsonify({'error': f'Manual tracking failed: {str(e)}'}), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=8080) 