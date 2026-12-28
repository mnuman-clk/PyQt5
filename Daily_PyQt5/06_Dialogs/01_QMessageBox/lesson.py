# sys: Qt'ye komut satırı argümanlarını ve işletim sistemine çıkış kodunu iletir.
import sys

# QApplication: olay döngüsü; QWidget: pencere; QLabel: gösterge.
# QPushButton: tıklama; QVBoxLayout: dikey düzen; QMessageBox: modal mesaj.
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QPushButton, QVBoxLayout, QMessageBox


class Window(QWidget):
    # __init__ nesne kurulurken çalışır; self mevcut pencereyi temsil eder.
    def __init__(self):
        # Üst sınıfın Qt altyapısını başlatır.
        super().__init__()
        # Pencerenin başlığını belirler.
        self.setWindowTitle("Ölçüm laboratuvarı")
        self.count = 0
        # Sonucu gösterecek etiket ve işlem düğmeleri oluşturur.
        self.label = QLabel("Örnek: 0")
        sample = QPushButton("Örnek al")
        reset = QPushButton("Sıfırla")
        # Layout'un sahibi bu penceredir.
        layout = QVBoxLayout(self)
        # Widget'ları sırayla yerleşime ekler.
        for widget in (self.label, sample, reset):
            layout.addWidget(widget)
        # Tıklamaları ilgili metotlara bağlar; parantez kullanılmaz.
        sample.clicked.connect(self.sample)
        reset.clicked.connect(self.reset)

    def sample(self):
        self.count += 1
        # Etiketi güncel sayaçla değiştirir.
        self.label.setText(f"Örnek: {self.count}")
        # parent, başlık, mesaj: bilgi kutusu açar; OK ile kapanır.
        QMessageBox.information(self, "Ölçüm", "Simüle edilen değer: 5.00 V")

    def reset(self):
        # parent, başlık, mesaj, düğme maskesi, varsayılan düğme.
        # | iki düğmeyi birleştirir; Cancel güvenli varsayılandır.
        # Dönüş değeri seçilen standart düğmedir.
        reply = QMessageBox.question(
            self, "Onay", "Sayaç sıfırlansın mı?",
            QMessageBox.Yes | QMessageBox.Cancel, QMessageBox.Cancel
        )
        # Sadece açık onay varsa bellekteki sayaç değişir.
        if reply == QMessageBox.Yes:
            self.count = 0
            # Etiketi yeni durumla eşleştirir.
            self.label.setText("Örnek: 0")


if __name__ == "__main__":
    # sys.argv komut satırı seçeneklerini Qt'ye aktarır.
    app = QApplication(sys.argv)
    window = Window()
    # Pencereyi görünür yapar.
    window.show()
    # exec_ olay döngüsünü yürütür; sys.exit dönüş kodunu iletir.
    sys.exit(app.exec_())
