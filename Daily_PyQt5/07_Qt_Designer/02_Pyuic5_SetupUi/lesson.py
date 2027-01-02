# sys: komut satırı argümanları ve çıkış kodu için.
import sys
# QApplication olay döngüsünü, QWidget temel pencereyi sağlar.
from PyQt5.QtWidgets import QApplication, QWidget
# Ui_Panel, pyuic5 ile üretilen arayüz kurulum sınıfıdır.
from ui_panel import Ui_Panel


class Panel(QWidget):
    # __init__ nesne oluşturulurken çalışır; self mevcut penceredir.
    def __init__(self):
        # QWidget altyapısını başlatır.
        super().__init__()
        # Tasarım yardımcısını oluşturur; henüz widget kurulmadı.
        self.ui = Ui_Panel()
        # Tasarımı mevcut QWidget üzerinde kurar.
        self.ui.setupUi(self)
        # Düğmenin tıklama sinyalini ölçüm metoduna bağlar.
        self.ui.sampleButton.clicked.connect(self.sample)

    def sample(self):
        # Etiket metnini simüle edilen gerilimle değiştirir.
        self.ui.resultLabel.setText("5.00 V")


if __name__ == "__main__":
    # sys.argv komut satırı argümanlarını Qt'ye iletir.
    app = QApplication(sys.argv)
    window = Panel()
    # Pencereyi görünür yapar.
    window.show()
    # Olay döngüsü tıklamaları işler; çıkış kodu sisteme iletilir.
    sys.exit(app.exec_())
