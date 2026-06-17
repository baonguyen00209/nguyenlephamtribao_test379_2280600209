# -*- coding: utf-8 -*-
import sys
import requests
import os
from PyQt5 import QtCore, QtGui, QtWidgets

# Cấu hình đường dẫn plugin
os.environ['QT_QPA_PLATFORM_PLUGIN_PATH'] = "../platforms"

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(703, 470)
        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")
        
        self.txt_info = QtWidgets.QTextEdit(self.centralwidget)
        self.txt_info.setGeometry(QtCore.QRect(140, 120, 461, 71))
        self.txt_info.setObjectName("txt_info")
        
        self.label = QtWidgets.QLabel(self.centralwidget)
        self.label.setGeometry(QtCore.QRect(320, 50, 81, 21))
        self.label.setObjectName("label")
        
        self.btn_gen_keys = QtWidgets.QPushButton(self.centralwidget)
        self.btn_gen_keys.setGeometry(QtCore.QRect(420, 80, 91, 21))
        self.btn_gen_keys.setObjectName("btn_gen_keys")
        
        self.label_2 = QtWidgets.QLabel(self.centralwidget)
        self.label_2.setGeometry(QtCore.QRect(60, 120, 81, 21))
        self.label_2.setObjectName("label_2")
        
        self.label_3 = QtWidgets.QLabel(self.centralwidget)
        self.label_3.setGeometry(QtCore.QRect(70, 220, 61, 21))
        self.label_3.setObjectName("label_3")
        
        self.btn_sign = QtWidgets.QPushButton(self.centralwidget)
        self.btn_sign.setGeometry(QtCore.QRect(200, 320, 91, 21))
        self.btn_sign.setObjectName("btn_sign")
        
        self.btn_verify = QtWidgets.QPushButton(self.centralwidget)
        self.btn_verify.setGeometry(QtCore.QRect(440, 320, 91, 21))
        self.btn_verify.setObjectName("btn_verify")
        
        self.txt_sign = QtWidgets.QTextBrowser(self.centralwidget)
        self.txt_sign.setGeometry(QtCore.QRect(140, 220, 461, 71))
        self.txt_sign.setObjectName("txt_sign")
        
        MainWindow.setCentralWidget(self.centralwidget)
        
        self.retranslateUi(MainWindow)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)
        
        # Kết nối sự kiện
        self.btn_gen_keys.clicked.connect(self.call_gen_keys)
        self.btn_sign.clicked.connect(self.call_sign)
        self.btn_verify.clicked.connect(self.call_verify)

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "ECC Cipher Dashboard"))
        self.label.setText(_translate("MainWindow", "ECC CIPHER"))
        self.btn_gen_keys.setText(_translate("MainWindow", "Generate Keys"))
        self.label_2.setText(_translate("MainWindow", "Information:"))
        self.label_3.setText(_translate("MainWindow", "Signature:"))
        self.btn_sign.setText(_translate("MainWindow", "Sign"))
        self.btn_verify.setText(_translate("MainWindow", "Verify"))

    # --- LOGIC XỬ LÝ ---
    def call_gen_keys(self):
        try:
            requests.get("http://127.0.0.1:5000/api/ecc/generate_keys")
            QtWidgets.QMessageBox.information(None, "Thông báo", "ECC Keys generated!")
        except Exception as e:
            QtWidgets.QMessageBox.critical(None, "Lỗi", f"Không kết nối được server: {e}")

    def call_sign(self):
        try:
            msg = self.txt_info.toPlainText()
            res = requests.post("http://127.0.0.1:5000/api/ecc/sign", json={"message": msg})
            if res.status_code == 200:
                self.txt_sign.setText(res.json()['signature'])
        except Exception as e:
            QtWidgets.QMessageBox.critical(None, "Lỗi", f"Sign failed: {e}")

    def call_verify(self):
        try:
            payload = {"message": self.txt_info.toPlainText(), "signature": self.txt_sign.toPlainText()}
            res = requests.post("http://127.0.0.1:5000/api/ecc/verify", json=payload)
            is_valid = res.json().get('is_verified')
            QtWidgets.QMessageBox.information(None, "Kết quả", "HỢP LỆ" if is_valid else "KHÔNG HỢP LỆ")
        except Exception as e:
            QtWidgets.QMessageBox.critical(None, "Lỗi", f"Verify failed: {e}")

if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    MainWindow = QtWidgets.QMainWindow()
    ui = Ui_MainWindow()
    ui.setupUi(MainWindow)
    MainWindow.show()
    sys.exit(app.exec_())