# sys: komut satırı argümanlarını ve uygulamanın çıkış kodunu yönetmek için kullanılır.
import sys

# QtWidgets arayüz sınıflarını içerir: QApplication uygulamayı, QWidget pencereyi,
# QComboBox açılır listeyi, QLabel ise sonuç metnini oluşturur.
from PyQt5.QtWidgets import QApplication, QWidget, QComboBox, QLabel


class ChannelWindow(QWidget):
    # __init__ pencere oluşturulurken çalışır; self mevcut pencere nesnesidir.
    def __init__(self):
        # super().__init__() QWidget altyapısını hazırlar.
        super().__init__()
        # setWindowTitle(metin) başlığı belirler; resize(genişlik, yükseklik) boyutu ayarlar.
        self.setWindowTitle("Kanal seçimi")
        self.resize(380, 150)

        # QComboBox(parent) listeyi bu pencerenin çocuğu olarak oluşturur.
        self.combo = QComboBox(self)
        # setGeometry(x, y, genişlik, yükseklik) elemanın pencere içindeki yerini belirler.
        self.combo.setGeometry(20, 20, 340, 30)
        # addItem(metin) tek seçenek, addItems(liste) birden fazla seçenek ekler.
        self.combo.addItem("Gerilim")
        self.combo.addItems(["Akım", "Sıcaklık"])

        # QLabel(metin, parent) seçim sonucunu göstermek için etiket oluşturur.
        self.result = QLabel("", self)
        # Etikete sonuç metninin sığacağı alanı ayırır.
        self.result.setGeometry(20, 65, 340, 30)

        # currentIndexChanged[int] yeni sıra numarasını gönderir; connect fonksiyonu bağlar.
        self.combo.currentIndexChanged[int].connect(self.refresh)
        # İlk seçimi de göstermek için currentIndex() ile mevcut indeksi alırız.
        self.refresh(self.combo.currentIndex())

    def refresh(self, index):
        # currentText() seçilen metni string olarak verir; -1 seçim olmadığını gösterir.
        text = self.combo.currentText() if index >= 0 else "Seçim yok"
        # setText(metin) etiketi yeni seçimle günceller.
        self.result.setText(f"İndeks: {index} | Kanal: {text}")


def main():
    # sys.argv komut satırı argümanlarıdır; QApplication Qt olay altyapısını kurar.
    app = QApplication(sys.argv)
    window = ChannelWindow()
    # show() pencereyi görünür yapar.
    window.show()
    # exec_() olay döngüsünü çalıştırır; sys.exit(kod) çıkış kodunu işletim sistemine iletir.
    sys.exit(app.exec_())


# Dosya doğrudan çalıştırılırsa main çağrılır.
if __name__ == "__main__":
    main()
