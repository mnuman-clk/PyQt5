# AI destekli eğitim örneği.
# sys: Komut satırı argümanlarını ve çıkış kodunu yönetir.
import sys

# QApplication olay döngüsünü, QWidget pencereyi, QVBoxLayout dikey düzeni sağlar.
# QLabel sonuç gösterir, QPushButton tıklama alır, QInputDialog veri ister.
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QLabel, QPushButton, QInputDialog
)


class Panel(QWidget):
    # __init__ nesne kurulurken çalışır; self mevcut paneldir.
    def __init__(self):
        # QWidget altyapısını başlatır.
        super().__init__()
        # Pencere başlığını belirler.
        self.setWindowTitle("Simüle edilen ölçüm ayarı")
        self.voltage = 5.0
        # Dikey düzeni bu panele bağlar.
        layout = QVBoxLayout(self)
        # Başlangıç metnini gösteren etiket ve işlem düğmesi.
        self.label = QLabel("Referans: 5.00 V")
        button = QPushButton("Referansı değiştir")
        # Widget'ları sırayla düzene ekler.
        layout.addWidget(self.label)
        layout.addWidget(button)
        # Tıklama sinyalini metoda bağlar; parantez kullanmayız.
        button.clicked.connect(self.change_voltage)

    def change_voltage(self):
        # Sırasıyla sahip, başlık, açıklama, başlangıç, alt/üst sınır, ondalık basamak.
        # getDouble (float, bool) döndürür; ok kullanıcı onayını belirtir.
        value, ok = QInputDialog.getDouble(
            self, "Referans", "Gerilim (V):", self.voltage, 0.0, 24.0, 2
        )
        if ok:
            self.voltage = value
            # Onaylanan değeri iki ondalıkla etikete yazar.
            self.label.setText(f"Referans: {value:.2f} V")


if __name__ == "__main__":
    # sys.argv ile komut satırı seçeneklerini Qt'ye aktarır.
    app = QApplication(sys.argv)
    panel = Panel()
    # Pencereyi görünür yapar.
    panel.show()
    # Olay döngüsü kapanana kadar çalışır; çıkış kodu işletim sistemine gider.
    sys.exit(app.exec_())
