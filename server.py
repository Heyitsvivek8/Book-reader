from flask import Flask, request, jsonify, send_file
from flask_cors import CORS
import os
from werkzeug.utils import secure_filename

app = Flask(__name__)
CORS(app, supports_credentials=True)

UPLOAD_FOLDER = "books"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route('/upload', methods=['POST'])
def upload():
    if 'file' not in request.files:
        return jsonify({"error": "No file"}), 400

    file = request.files['file']
    if file.filename == '':
        return jsonify({"error": "Empty filename"}), 400

    filename = secure_filename(file.filename)
    path = os.path.join(UPLOAD_FOLDER, filename)

    try:
        file.save(path)
        return jsonify({"message": "saved", "name": filename})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/books', methods=['GET'])
def list_books():
    return jsonify(os.listdir(UPLOAD_FOLDER))

@app.route('/book/<path:name>', methods=['GET'])
def get_book(name):
    path = os.path.join(UPLOAD_FOLDER, name)
    if not os.path.exists(path):
        return jsonify({"error": "not found"}), 404
    return send_file(path)

@app.route('/delete/<path:name>', methods=['DELETE'])
def delete_book(name):
    path = os.path.join(UPLOAD_FOLDER, name)
    if os.path.exists(path):
        os.remove(path)
        return jsonify({"message": "deleted"})
    return jsonify({"error": "not found"}), 404

if __name__ == '__main__':
    app.run(debug=True)

