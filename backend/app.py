from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

names = []

@app.route('/api/save-name', methods=['POST'])
def save_name():
    data = request.get_json()
    name = data.get('name')
    if name:
        names.append(name)
        return jsonify({"success": True, "names": names})
    return jsonify({"success": False, "message": "Name is required"}), 400

@app.route('/api/names', methods=['GET'])
def get_names():
    return jsonify({"names": names})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
