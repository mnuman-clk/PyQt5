# sys: Qt'ye komut satırı argümanlarını ve işletim sistemine çıkış kodunu iletir.
import sys
# QApplication olay döngüsünü, QMainWindow ana pencereyi, QWidget içerik kabını sağlar.
# QVBoxLayout dikey yerleşim, QLabel gösterge, QPushButton tıklama elemanıdır.
from PyQt5.QtWidgets import QApplication, QMainWindow, QWidget, QVBoxLayout, QLabel, QPushButton


class Window(QMainWindow):
    # __init__ nesne oluşturulurken çalışır; self bu pencereyi temsil eder.
    def __init__(self):
        # Ana sınıfın Qt altyapısını başlatır.
        super().__init__()
        # Başlık metnini ve başlangıç boyutunu (genişlik, yükseklik; piksel) ayarlar.
        self.setWindowTitle("Ölçüm paneli")
        self.resize(420, 240)
        # Merkezi içerik için bağımsız bir QWidget oluşturur.
        panel = QWidget()
        # QMainWindow kendi yerleşimine sahiptir; layout'u panel üzerine kurarız.
        layout = QVBoxLayout(panel)
        # Başlangıç metni ve düğme yazısı.
        self.result = QLabel("Ölçüm bekleniyor")
        button = QPushButton("Örnek al")
        # Widget'ları dikey yerleşime sırasıyla ekler.
        layout.addWidget(self.result)
        layout.addWidget(button)
        # Paneli ana pencerenin merkezine yerleştirir; sahiplik pencereye geçer.
        self.setCentralWidget(panel)
        # Tıklama sinyalini fonksiyona bağlar; parantez kullanılmaz.
        button.clicked.connect(self.sample)

    def sample(self):
        # Simüle edilmiş ölçümü etiketin yeni metni olarak gösterir.
        self.result.setText("5.00 V")


if __name__ == "__main__":
    # sys.argv komut satırı argümanlarıdır; QApplication bunları işler.
    app = QApplication(sys.argv)
    window = Window()
    # Pencereyi görünür yapar.
    window.show()
    # exec_ olay döngüsünü çalıştırır; sys.exit dönüş kodunu işletim sistemine iletir.
    sys.exit(app.exec_())
