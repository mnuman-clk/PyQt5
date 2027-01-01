# sys: komut satırı argümanları ve çıkış kodu için.
import sys
# Path: dosya yolunu betiğin konumuna göre oluşturur.
from pathlib import Path
# uic: XML arayüzünü çalışma anında Qt nesnelerine dönüştürür.
from PyQt5 import uic
# QApplication olay döngüsünü, QWidget temel pencereyi sağlar.
from PyQt5.QtWidgets import QApplication, QWidget

# resolve mutlak yolu, parent dosyanın klasörünü verir.
UI_PATH = Path(__file__).resolve().parent / "panel.ui"


class Panel(QWidget):
    # __init__ nesne oluşturulurken çalışır; self mevcut paneldir.
    def __init__(self):
        # QWidget altyapısını başlatmadan arayüz yüklenemez.
        super().__init__()
        # İlk parametre XML yolu, ikinci parametre doldurulacak QWidget.
        # loadUi mevcut nesneyi döndürür ve isimli widget'ları ekler.
        uic.loadUi(str(UI_PATH), self)
        # clicked sinyalini ölçüm metoduna bağlar; parantez kullanılmaz.
        self.sampleButton.clicked.connect(self.sample)

    def sample(self):
        # setText etikete simüle edilen gerilimi yazar.
        self.resultLabel.setText("5.00 V")


if __name__ == "__main__":
    # sys.argv komut satırı argümanlarını Qt'ye aktarır.
    app = QApplication(sys.argv)
    # Tasarımı yükleyen panel nesnesini oluşturur.
    window = Panel()
    # Pencereyi görünür yapar.
    window.show()
    # exec_ olay döngüsünü çalıştırır; exit dönüş kodunu iletir.
    sys.exit(app.exec_())
