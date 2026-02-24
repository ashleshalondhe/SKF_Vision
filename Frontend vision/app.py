import werkzeug
import urllib.parse
# Patch for Werkzeug 3.0+ compatibility
werkzeug.urls.url_quote = urllib.parse.quote 

from flask import Flask, request, jsonify
from flask_cors import CORS
import pandas as pd
import os

app = Flask(__name__)
CORS(app) 

# Configuration
EXCEL_PATH = r"C:\Ajay\Traceabilityapp\users.xlsx"
PORT = 5050  # Updated per your request

def ensure_excel_exists():
    """Ensures the Excel file exists with the correct headers."""
    if not os.path.exists(EXCEL_PATH):
        df = pd.DataFrame(columns=['Email', 'Password', 'Role'])
        df.to_excel(EXCEL_PATH, index=False)

@app.route('/login', methods=['POST'])
def login():
    try:
        data = request.json
        email = data.get('email', '').strip()
        password = str(data.get('password', ''))
        role = data.get('role')

        if not os.path.exists(EXCEL_PATH):
            return jsonify({"message": "Database not initialized"}), 500

        df = pd.read_excel(EXCEL_PATH)
        df.columns = df.columns.str.strip()
        
        # Match user with case-insensitive email check
        user = df[
            (df['Email'].str.lower() == email.lower()) & 
            (df['Password'].astype(str) == password) & 
            (df['Role'] == role)
        ]
        
        if not user.empty:
            return jsonify({"status": "success", "role": role}), 200
        
        return jsonify({"message": "Invalid email, password, or role"}), 401

    except Exception as e:
        return jsonify({"message": f"Server Error: {str(e)}"}), 500

@app.route('/signup', methods=['POST'])
def signup():
    try:
        data = request.json
        email = data.get('email', '').strip()
        password = str(data.get('password', ''))
        role = data.get('role')

        ensure_excel_exists()
        df = pd.read_excel(EXCEL_PATH)

        if email.lower() in df['Email'].astype(str).str.lower().values:
            return jsonify({"message": "User already exists"}), 400

        new_user = pd.DataFrame([{'Email': email, 'Password': password, 'Role': role}])
        df = pd.concat([df, new_user], ignore_index=True)
        df.to_excel(EXCEL_PATH, index=False)

        return jsonify({"status": "success"}), 201
    except Exception as e:
        return jsonify({"message": f"Signup failed: {str(e)}"}), 500

if __name__ == '__main__':
    # Initialize file on startup
    ensure_excel_exists()
    app.run(debug=True, port=PORT)