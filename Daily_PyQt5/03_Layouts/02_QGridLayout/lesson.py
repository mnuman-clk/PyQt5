# sys: komut satırı argümanlarını ve çıkış kodunu yönetmek için kullanılır.
import sys
# QtWidgets: masaüstü arayüzü kurar; QApplication olayları, QWidget pencereyi yönetir.
# QGridLayout hücreleri düzenler, QLabel bilgi gösterir, QPushButton komut alır.
from PyQt5.QtWidgets import QApplication, QWidget, QGridLayout, QLabel, QPushButton


class Panel(QWidget):
    # __init__ nesne oluşturulurken çalışır; self mevcut pencereyi temsil eder.
    def __init__(self):
        # super() üst sınıfın pencere altyapısını başlatır.
        super().__init__()
        # Başlığı ve başlangıç boyutunu ayarla (genişlik, yükseklik).
        self.setWindowTitle("Ölçüm paneli")
        self.resize(420, 220)
        # Parent olarak self verilince grid pencerenin ana layout'u olur.
        grid = QGridLayout(self)
        # QLabel metin gösterir; self.result daha sonra güncellenecek etikettir.
        self.result = QLabel("Ölçüm bekleniyor")
        # QPushButton tıklanabilir bir düğme oluşturur.
        measure = QPushButton("Örnek al")
        reset = QPushButton("Temizle")
        # addWidget(widget, satır, sütun, satır sayısı, sütun sayısı).
        # Sonuç etiketi sıfırıncı satırda iki sütunu kaplar.
        grid.addWidget(self.result, 0, 0, 1, 2)
        # Düğmeleri ikinci satırın ayrı hücrelerine yerleştir.
        grid.addWidget(measure, 1, 0)
        grid.addWidget(reset, 1, 1)
        # Yatay ve dikey hücre aralıklarını mantıksal piksel olarak belirle.
        grid.setHorizontalSpacing(12)
        grid.setVerticalSpacing(8)
        # Sütunlara göreli büyüme ağırlığı ver.
        grid.setColumnStretch(0, 1)
        grid.setColumnStretch(1, 2)
        # clicked sinyalini connect ile ilgili metoda bağla.
        measure.clicked.connect(self.measure)
        reset.clicked.connect(self.reset)

    def measure(self):
        # setText mevcut etiketi günceller; değerler simülasyondur.
        self.result.setText("5.00 V / 20 mA")

    def reset(self):
        # Etiketi başlangıç durumuna döndür.
        self.result.setText("Ölçüm bekleniyor")


if __name__ == "__main__":
    # sys.argv komut satırı listesidir; QApplication Qt altyapısını kurar.
    app = QApplication(sys.argv)
    window = Panel()
    # show pencereyi görünür yapar.
    window.show()
    # exec_ olay döngüsünü çalıştırır; sys.exit çıkış kodunu iletir.
    sys.exit(app.exec_())
