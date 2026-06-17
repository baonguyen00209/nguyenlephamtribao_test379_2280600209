import sys
import os
from flask import Flask, request, jsonify

# Tự động thêm thư mục gốc (cau2) vào hệ thống để tránh lỗi ModuleNotFoundError
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from cipher.caesar.caesar_cipher import CaesarCipher

app = Flask(__name__)

# Khởi tạo thuật toán Caesar Cipher
caesar_cipher = CaesarCipher()

# API Mã hóa Caesar
@app.route("/api/caesar/encrypt", methods=["POST"])
def caesar_encrypt():
    try:
        data = request.json
        plain_text = data['plain_text']
        key = int(data['key'])
        encrypted_text = caesar_cipher.encrypt_text(plain_text, key)
        return jsonify({'encrypted_message': encrypted_text})
    except Exception as e:
        return jsonify({'error': str(e)}), 400

# API Giải mã Caesar
@app.route("/api/caesar/decrypt", methods=["POST"])
def caesar_decrypt():
    try:
        data = request.json
        cipher_text = data['cipher_text']
        key = int(data['key'])
        decrypted_text = caesar_cipher.decrypt_text(cipher_text, key)
        return jsonify({'decrypted_message': decrypted_text})
    except Exception as e:
        return jsonify({'error': str(e)}), 400

# Khởi chạy Server Flask
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)