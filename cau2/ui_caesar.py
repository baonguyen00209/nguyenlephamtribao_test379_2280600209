import sys
import os
import tkinter as tk
from tkinter import messagebox

# Tự động cấu hình đường dẫn hệ thống để nhận diện thư mục cipher
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from cipher.caesar.caesar_cipher import CaesarCipher

class CaesarUI:
    def __init__(self, root):
        self.root = root
        self.root.title("CAESAR CIPHER TOOL - LAB 06")
        self.root.geometry("500x400")
        self.root.resizable(False, False)
        
        self.cipher = CaesarCipher()
        
        # Tiêu đề ứng dụng
        title_label = tk.Label(root, text="MÃ HÓA & GIẢI MÃ CAESAR", font=("Arial", 16, "bold"), fg="blue")
        title_label.pack(pady=10)
        
        # Ô nhập Văn bản (Plaintext / Ciphertext)
        tk.Label(root, text="Nhập văn bản:", font=("Arial", 10, "bold")).pack(anchor="w", padx=20)
        self.txt_input = tk.Entry(root, font=("Arial", 11), width=50)
        self.txt_input.pack(pady=5, padx=20)
        
        # Ô nhập Khóa K (Shift)
        tk.Label(root, text="Nhập khóa K (Số nguyên):", font=("Arial", 10, "bold")).pack(anchor="w", padx=20)
        self.txt_key = tk.Entry(root, font=("Arial", 11), width=15)
        self.txt_key.pack(pady=5, padx=20)
        
        # Khung chứa các nút bấm
        btn_frame = tk.Frame(root)
        btn_frame.pack(pady=15)
        
        btn_encrypt = tk.Button(btn_frame, text="🔒 Mã hóa", font=("Arial", 11, "bold"), bg="#4CAF50", fg="white", width=12, command=self.handle_encrypt)
        btn_encrypt.grid(row=0, column=0, padx=10)
        
        btn_decrypt = tk.Button(btn_frame, text="🔓 Giải mã", font=("Arial", 11, "bold"), bg="#2196F3", fg="white", width=12, command=self.handle_decrypt)
        btn_decrypt.grid(row=0, column=1, padx=10)
        
        # Ô hiển thị Kết quả
        tk.Label(root, text="Kết quả:", font=("Arial", 10, "bold")).pack(anchor="w", padx=20)
        self.txt_output = tk.Entry(root, font=("Arial", 11, "bold"), width=50, fg="green")
        self.txt_output.pack(pady=5, padx=20)
        
    def get_key(self):
        try:
            return int(self.txt_key.get())
        except ValueError:
            messagebox.showerror("Lỗi dữ liệu", "Khóa K phải là một số nguyên dương!")
            return None
            
    def handle_encrypt(self):
        text = self.txt_input.get()
        key = self.get_key()
        if key is not None:
            # Gọi hàm mã hóa từ file caesar_cipher.py của bạn
            result = self.cipher.encrypt_text(text, key)
            self.txt_output.delete(0, tk.END)
            self.txt_output.insert(0, result)
            
    def handle_decrypt(self):
        text = self.txt_input.get()
        key = self.get_key()
        if key is not None:
            # Gọi hàm giải mã từ file caesar_cipher.py của bạn
            result = self.cipher.decrypt_text(text, key)
            self.txt_output.delete(0, tk.END)
            self.txt_output.insert(0, result)

if __name__ == "__main__":
    root = tk.Tk()
    app = CaesarUI(root)
    root.mainloop()