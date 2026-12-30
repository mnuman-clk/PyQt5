# sys: Örnek numarasını ve uygulama çıkış kodunu yönetir.
import sys

# QApplication olay döngüsü, QWidget pencere, QVBoxLayout dikey düzen sağlar.
# QLabel sonuç gösterir, QPushButton tıklama alır, QFileDialog yol seçtirir.
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QLabel, QPushButton, QFileDialog
)


class Example(QWidget):
    # self pencere nesnesidir; number çalıştırılacak örneği seçer.
    def __init__(self, number):
        # Üst sınıfın Qt nesnesini başlat.
        super().__init__()
        # Başlık ve başlangıç boyutu (piksel).
        self.setWindowTitle(f"QFileDialog - Örnek {number}")
        self.resize(500, 200)
        # Pencereye dikey düzen bağla.
        layout = QVBoxLayout(self)
        # Sonuç etiketini başlangıç metniyle oluştur.
        self.label = QLabel("Seçim bekleniyor")
        # Sonuç etiketini düzene ekle.
        layout.addWidget(self.label)
        if number == "1":
            self.add_button(layout, "Klasör seç", self.choose_directory)
        else:
            self.add_button(layout, "CSV dosyalarını seç", self.choose_multiple)
            self.add_button(layout, "Rapor hedefi seç", self.choose_save)

    def add_button(self, layout, title, slot):
        # title düğme metnidir; slot tıklamada çağrılacak fonksiyondur.
        button = QPushButton(title)
        # Düğmeyi düzene ekle ve tıklama sinyalini bağla.
        layout.addWidget(button)
        button.clicked.connect(slot)

    def choose_directory(self):
        # Sahip, başlık, başlangıç dizini; dönüş yalnızca klasör yoludur.
        path = QFileDialog.getExistingDirectory(self, "Çalışma klasörü", "")
        if path:
            # Onaylanan klasörü göster.
            self.label.setText(path)

    def choose_multiple(self):
        # Sahip, başlık, başlangıç dizini, filtre; dönüş (yol listesi, filtre).
        paths, _ = QFileDialog.getOpenFileNames(
            self, "CSV dosyaları", "", "CSV (*.csv)"
        )
        if paths:
            # len dosya sayısını, join yolları satır satır birleştirir.
            self.label.setText(f"{len(paths)} dosya:\n" + "\n".join(paths))

    def choose_save(self):
        # Sahip, başlık, önerilen dosya adı, filtre; dönüş (yol, filtre).
        path, _ = QFileDialog.getSaveFileName(
            self, "Rapor hedefi", "olcum.txt", "Metin (*.txt)"
        )
        if path:
            # Yalnızca hedefi göster; dosya oluşturulmaz veya üzerine yazılmaz.
            self.label.setText(f"Kaydetme hedefi: {path}")


if __name__ == "__main__":
    # sys.argv[1:] program adından sonraki örnek numarasını verir.
    if sys.argv[1:] not in (["1"], ["2"]):
        sys.exit("Kullanım: python examples.py 1 veya 2")
    number = sys.argv[1]
    # Qt'ye program adını ilet; örnek numarası Qt seçeneği değildir.
    app = QApplication(sys.argv[:1])
    window = Example(number)
    # Pencereyi göster ve olay döngüsünü başlat.
    window.show()
    sys.exit(app.exec_())
