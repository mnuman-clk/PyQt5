# sys: komut satırı argümanlarını almak ve çıkış kodunu iletmek için kullanılır.
import sys

# QtWidgets: arayüz elemanlarını içerir; QApplication olayları yönetir, QWidget pencere oluşturur.
# QLabel bilgi gösterir, QPushButton kullanıcıdan tıklama alır.
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QPushButton


# QWidget'ten türeyerek pencere ve elemanlarını tek sınıfta topluyoruz.
class StatusPanel(QWidget):
    # __init__ nesne oluşturulurken çalışır; self o nesneyi temsil eder.
    def __init__(self):
        # super().__init__() üst sınıfın pencere altyapısını hazırlar.
        super().__init__()
        # setWindowTitle(metin) pencerenin başlığını belirler.
        self.setWindowTitle("Durum paneli")
        # setFixedSize(genislik, yukseklik) sabit koordinatlı örneğin boyutunu korur.
        self.setFixedSize(360, 160)

        # QLabel(metin, parent) düzenlenemeyen yazıyı belirtilen pencereye ekler.
        self.label = QLabel("Durum: Bekliyor", self)
        # setGeometry(x, y, w, h) elemanın konumunu ve boyutunu ayarlar.
        self.label.setGeometry(20, 20, 320, 35)

        # QPushButton(metin, parent) belirtilen pencereye bir komut butonu ekler.
        self.button = QPushButton("Durumu güncelle", self)
        # setGeometry(x, y, w, h) butonu etiketin altına yerleştirir.
        self.button.setGeometry(20, 70, 200, 40)

        # clicked tıklama sinyalidir; connect(fonksiyon) çağrılacak metodu kaydeder.
        # Parantez kullanmıyoruz: fonksiyon şimdi değil, tıklanınca çalışmalı.
        self.button.clicked.connect(self.update_status)

    def update_status(self):
        # setText(metin) mevcut QLabel nesnesinin yazısını değiştirir.
        self.label.setText("Durum: Güncellendi")


def main():
    # sys.argv argüman listesidir; QApplication bu listeyle Qt altyapısını kurar.
    app = QApplication(sys.argv)
    # StatusPanel() pencereyi ve alt elemanlarını oluşturur.
    window = StatusPanel()
    # show() pencereyi ve görünür alt elemanlarını ekrana getirir.
    window.show()
    # exec_() olay döngüsünü çalıştırır; sys.exit(kod) çıkış kodunu iletir.
    sys.exit(app.exec_())


# Dosya doğrudan çalıştırıldığında main çağrılır.
if __name__ == "__main__":
    main()
