import sys
from PyQt5.QtWidgets import *

class Calculate(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setGeometry(100,100,300,600)
        self.setWindowTitle("Hesap Makinesi")
        self.initUI()
    def initUI(self):
        self.first_number=QLabel("İlk sayiyi giriniz:",self)
        self.first_number.move(10,40)

        self.first_input=QLineEdit(self)
        self.first_input.move(100,40)

        self.second_number=QLabel("İkinci sayiyi giriniz:",self)
        self.second_number.move(10,70)

        self.second_input=QLineEdit(self)
        self.second_input.move(130,70)

        self.bttn=QPushButton("TOPLA",self)
        self.bttn.move(10,100)
        self.bttn.clicked.connect(self.bttntopla)

        self.bttn=QPushButton("ÇIKART",self)
        self.bttn.move(10,200)
        self.bttn.clicked.connect(self.bttncikar)

        self.bttn=QPushButton("ÇARP",self)
        self.bttn.move(10,300)
        self.bttn.clicked.connect(self.bttncarp)

        self.bttn=QPushButton("BÖL",self)
        self.bttn.move(10,400)
        self.bttn.clicked.connect(self.bttnbol)

        self.text=QLabel("0",self)
        self.text.move(10,500)

    def bttntopla(self):
        self.text.setText(str(int(self.first_input.text())+int(self.second_input.text())))
    def bttncikar(self):
        self.text.setText(str(int(self.first_input.text())-int(self.second_input.text())))
    def bttncarp(self):
        self.text.setText(str(int(self.first_input.text())*int(self.second_input.text())))
    def bttnbol(self):
        self.text.setText(str(int(self.first_input.text())/int(self.second_input.text())))

def main():
    app=QApplication(sys.argv)
    win=Calculate()
    win.show()
    sys.exit(app.exec_())

main()
