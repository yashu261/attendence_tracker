from flask import Flask, render_template, request, jsonify
from datetime import datetime
import csv
import os

app = Flask(__name__)

DATA_FILE = os.path.join(os.path.dirname(__file__), 'attendance.csv')

def ensure_data_file():
    if not os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(['timestamp','name','status','note'])

def append_record(name, status, note=''):
    ensure_data_file()
    ts = datetime.now().isoformat(sep=' ', timespec='seconds')
    with open(DATA_FILE, 'a', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow([ts, name, status, note])

def read_records(limit=500):
    ensure_data_file()
    rows = []
    with open(DATA_FILE, 'r', newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            rows.append(row)
    return rows[-limit:][::-1]

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/checkin', methods=['POST'])
def checkin():
    data = request.json or {}
    name = data.get('name','').strip()
    note = data.get('note','').strip()
    if not name:
        return jsonify({'error':'Name is required'}), 400
    append_record(name, 'present', note)
    return jsonify({'success':True})

@app.route('/api/checkout', methods=['POST'])
def checkout():
    data = request.json or {}
    name = data.get('name','').strip()
    note = data.get('note','').strip()
    if not name:
        return jsonify({'error':'Name is required'}), 400
    append_record(name, 'absent', note)
    return jsonify({'success':True})

@app.route('/api/records', methods=['GET'])
def records():
    rows = read_records()
    return jsonify({'records':rows})

if __name__ == '__main__':
    ensure_data_file()
    app.run(debug=True, port=8000)
