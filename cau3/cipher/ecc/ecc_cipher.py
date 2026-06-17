import ecdsa
import os
import hashlib

# Tạo thư mục lưu trữ khóa nếu chưa tồn tại
if not os.path.exists('cipher/ecc/keys'):
    os.makedirs('cipher/ecc/keys')

class ECCCipher:
    def __init__(self):
        pass

    def generate_keys(self):
        # Tạo khóa riêng tư sử dụng đường cong tiêu chuẩn NIST256p (phổ biến và bảo mật)
        sk = ecdsa.SigningKey.generate(curve=ecdsa.NIST256p)
        vk = sk.get_verifying_key()  # Lấy khóa công khai từ khóa riêng tư

        with open('cipher/ecc/keys/privateKey.pem', 'wb') as p:
            p.write(sk.to_pem())

        with open('cipher/ecc/keys/publicKey.pem', 'wb') as p:
            p.write(vk.to_pem())

    def load_keys(self):
        with open('cipher/ecc/keys/privateKey.pem', 'rb') as p:
            sk = ecdsa.SigningKey.from_pem(p.read())

        with open('cipher/ecc/keys/publicKey.pem', 'rb') as p:
            vk = ecdsa.VerifyingKey.from_pem(p.read())

        return sk, vk

    def sign(self, message, key):
        """
        Ký dữ liệu bằng khóa riêng tư (Private Key) kết hợp thuật toán băm SHA-256
        """
        try:
            # Mã hóa thông điệp sang bytes sử dụng mã hóa utf-8 để tránh lỗi ký tiếng Việt / ký tự đặc biệt
            message_bytes = message.encode('utf-8')
            # Thực hiện ký thông điệp với hàm băm sha256 bắt buộc
            return key.sign(message_bytes, hashfunc=hashlib.sha256)
        except Exception as e:
            print(f"Error during ECC signing: {e}")
            raise e

    def verify(self, message, signature, key):
        """
        Xác thực chữ ký bằng khóa công khai (Public Key) được truyền từ API
        """
        try:
            message_bytes = message.encode('utf-8')
            # Sử dụng trực tiếp đối tượng 'key' (vk) được truyền từ API vào để xác thực chữ ký
            return key.verify(signature, message_bytes, hashfunc=hashlib.sha256)
        except (ecdsa.BadSignatureError, ecdsa.MalformedSignatureError):
            # Trả về False nếu chữ ký sai hoặc định dạng chữ ký không hợp lệ
            return False
        except Exception as e:
            print(f"Error during ECC verification: {e}")
            return False