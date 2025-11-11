from flask import Flask, render_template, jsonify
import json

app = Flask(__name__)

def load_data():
    with open('data/project.json', 'r', encoding='utf-8') as f:
        return json.load(f)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/subject')
def subject():
    data = load_data()
    return render_template('subject.html', subject=data['subject'])

@app.route('/rationale')
def rationale():
    data = load_data()
    return render_template('rationale.html', rationale=data['rationale'])

@app.route('/features')
def features():
    data = load_data()
    return render_template('features.html', features=data['features'])

@app.route('/environment')
def environment():
    data = load_data()
    return render_template('environment.html', environment=data['environment'])

@app.route('/team')
def team():
    data = load_data()
    return render_template('team.html', team=data['team'])

# API Endpoints
@app.route('/api/subject')
def api_subject():
    return jsonify(load_data()['subject'])

@app.route('/api/rationale')
def api_rationale():
    return jsonify(load_data()['rationale'])

@app.route('/api/features')
def api_features():
    return jsonify(load_data()['features'])

@app.route('/api/environment')
def api_environment():
    return jsonify(load_data()['environment'])

@app.route('/api/team')
def api_team():
    return jsonify(load_data()['team'])

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
