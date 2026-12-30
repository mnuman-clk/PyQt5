# sys: Komut satırı argümanlarını ve çıkış kodunu yönetir.
import sys

# QApplication olay döngüsünü, QWidget pencereyi yönetir.
# QVBoxLayout dikey yerleşim, QLabel metin, QPushButton tıklama sağlar.
# QFileDialog dosya ve klasör seçme pencerelerini açar.
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QLabel, QPushButton, QFileDialog
)


class Panel(QWidget):
    # __init__ nesne kurulurken çalışır; self bu pencereyi temsil eder.
    def __init__(self):
        # super() üst sınıfın Qt altyapısını başlatır.
        super().__init__()
        # Pencerenin başlığını ve piksel boyutunu belirle.
        self.setWindowTitle("Ölçüm dosyası seçimi")
        self.resize(500, 180)
        # self parametresi layout'u pencereye bağlar.
        layout = QVBoxLayout(self)
        # Başlangıç metni ve düğmenin görünen adı.
        self.label = QLabel("Henüz dosya seçilmedi")
        button = QPushButton("Ölçüm dosyası seç")
        # Widget'ları sırayla dikey yerleşime ekle.
        layout.addWidget(self.label)
        layout.addWidget(button)
        # Tıklama sinyali dosya seçme metodunu çağırır.
        button.clicked.connect(self.choose_file)

    def choose_file(self):
        # Parametreler: sahip, başlık, başlangıç dizini, dosya filtreleri.
        # ;; filtreleri ayırır. Dönüş: (dosya yolu, seçilen filtre).
        path, selected_filter = QFileDialog.getOpenFileName(
            self, "Ölçüm dosyası", "", "CSV (*.csv);;Metin (*.txt);;Tümü (*)"
        )
        # İptalde yol boştur; eski göstergeyi koru.
        if path:
            # Seçilen yolu ve filtreyi göster; dosyayı okumaz.
            self.label.setText(f"{path}\nFiltre: {selected_filter}")


if __name__ == "__main__":
    # sys.argv komut satırı seçeneklerini Qt'ye iletir.
    app = QApplication(sys.argv)
    window = Panel()
    # Pencereyi görünür yap.
    window.show()
    # exec_ olay döngüsünü çalıştırır; sys.exit çıkış kodunu iletir.
    sys.exit(app.exec_())
