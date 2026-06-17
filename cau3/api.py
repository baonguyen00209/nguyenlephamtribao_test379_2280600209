import sys
import os
from flask import Flask, request, jsonify

# Tự động thêm thư mục gốc (cau3) vào hệ thống để tránh lỗi ModuleNotFoundError
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Sửa lại đường dẫn import ECC cho chính xác với cây thư mục của bạn
from cipher.ecc.ecc_cipher import ECCCipher

# TẠM THỜI COMMENT DÒNG RSA BỊ LỖI NÀY LẠI:
# from cipher.rsa import RSACipher 

app = Flask(__name__)
# ... (các phần code phía dưới giữ nguyên) ...

# Khởi tạo đối tượng mã hóa

ecc_cipher = ECCCipher()

# ==========================================
# RSA CIPHER ALGORITHM ROUTING
# ==========================================

# ==========================================
# ECC CIPHER ALGORITHM ROUTING
# ==========================================
@app.route('/api/ecc/generate_keys', methods=['GET'])
def ecc_generate_keys():
    ecc_cipher.generate_keys()
    return jsonify({'message': 'ECC Keys generated successfully'})

@app.route('/api/ecc/sign', methods=['POST'])
def ecc_sign_message():
    data = request.json
    if not data or 'message' not in data:
        return jsonify({'error': 'Missing message'}), 400
        
    sk, _ = ecc_cipher.load_keys()
    signature = ecc_cipher.sign(data['message'], sk)
    return jsonify({'signature': signature.hex()})

@app.route('/api/ecc/verify', methods=['POST'])
def ecc_verify_signature():
    data = request.json
    if not data or 'message' not in data or 'signature' not in data:
        return jsonify({'error': 'Missing parameters'}), 400
        
    try:
        _, vk = ecc_cipher.load_keys()
        is_verified = ecc_cipher.verify(data['message'], bytes.fromhex(data['signature']), vk)
        return jsonify({'is_verified': is_verified})
    except Exception:
        return jsonify({'is_verified': False})

if __name__ == "__main__":
    # Chạy trên tất cả interface, cổng 5000
    app.run(host="0.0.0.0", port=5000, debug=True)