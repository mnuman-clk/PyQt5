# AI destekli eğitim örneği.
# sys: Komut satırı argümanlarını ve çıkış kodunu yönetir.
import sys
# QApplication olay döngüsünü, QWidget pencereyi, QVBoxLayout yerleşimi yönetir.
# QPushButton tıklama alır, QLabel sonucu gösterir.
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QPushButton, QLabel


class Counter(QWidget):
    # __init__ nesne oluşturulurken çalışır; self mevcut pencereyi temsil eder.
    def __init__(self):
        # Üst sınıfın Qt pencere altyapısını başlatır.
        super().__init__()
        # Pencere başlığını belirler.
        self.setWindowTitle("Örnek sayacı")
        self.count = 0
        # Parent olarak self verilince layout pencereye bağlanır.
        layout = QVBoxLayout(self)
        # Başlangıç metniyle sonuç etiketi ve iki düğme oluşturur.
        self.label = QLabel("Örnek: 0")
        sample = QPushButton("Örnek al")
        reset = QPushButton("Sıfırla")
        # Widget nesnelerini dikey sıraya ekler.
        for widget in (self.label, sample, reset):
            layout.addWidget(widget)
        # clicked(bool) tıklama bildirir; connect çağrılacak metodu kaydeder.
        # Parantez yok: metodu şimdi çalıştırmak istemiyoruz.
        sample.clicked.connect(self.increment)
        reset.clicked.connect(self.reset)

    def increment(self):
        self.count += 1
        self.refresh()

    def reset(self):
        self.count = 0
        self.refresh()

    def refresh(self):
        # setText(str) etiketteki mevcut metni değiştirir.
        self.label.setText(f"Örnek: {self.count}")


if __name__ == "__main__":
    # sys.argv komut satırı argümanlarını Qt'ye iletir.
    app = QApplication(sys.argv)
    window = Counter()
    # show pencereyi görünür yapar.
    window.show()
    # exec_ olay döngüsünü çalıştırır; exit dönüş kodunu işletim sistemine iletir.
    sys.exit(app.exec_())
