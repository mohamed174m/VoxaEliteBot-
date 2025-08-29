from flask import Flask, request, jsonify
from werkzeug.security import generate_password_hash, check_password_hash
import json
import os

app = Flask(__name__)

DB_FILE = 'users.json'

# تحميل البيانات عند البداية
if os.path.exists(DB_FILE):
    with open(DB_FILE, 'r') as f:
        users = json.load(f)
else:
    users = []

def save_users():
    with open(DB_FILE, 'w') as f:
        json.dump(users, f, indent=4)

# GET: إرجاع كل المستخدمين
@app.route('/users', methods=['GET'])
def get_users():
    return jsonify(users), 200

# POST: إضافة مستخدم جديد
@app.route('/users', methods=['POST'])
def add_user():
    data = request.get_json()
    required_fields = ['name', 'password', 'points', 'email']
    if not all(field in data for field in required_fields):
        return jsonify({"error": "Missing fields"}), 400

    # تشفير كلمة السر
    hashed_password = generate_password_hash(data['password'])

    user = {
        "name": data['name'],
        "password": hashed_password,
        "points": data['points'],
        "email": data['email']
    }

    users.append(user)
    save_users()  # حفظ البيانات بعد الإضافة
    return jsonify({"message": "User added"}), 201

# DELETE: حذف مستخدم حسب الاسم
@app.route('/users/<string:name>', methods=['DELETE'])
def delete_user(name):
    global users
    users = [u for u in users if u['name'] != name]
    save_users()  # حفظ البيانات بعد الحذف
    return jsonify({"message": f"User {name} deleted"}), 200

@app.route('/')
def home():
    return "Server is running!"

if __name__ == '__main__':
    # لتشغيل HTTPS محلي (تحتاج شهادة SSL)
    # app.run(host='0.0.0.0', port=5000, ssl_context=('cert.pem', 'key.pem'))
    
    # تشغيل بدون HTTPS (اختبار محلي)
    app.run(host='0.0.0.0', port=5000, debug=True)
