# sys: örnek numarasını okur ve çıkış kodunu iletir.
import sys

# QApplication: olay döngüsü; QWidget: pencere; QVBoxLayout: dikey düzen.
# QPushButton: tıklama; QDoubleSpinBox: sayısal giriş; QMessageBox: mesaj kutusu.
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QPushButton, QDoubleSpinBox, QMessageBox


class Examples(QWidget):
    # __init__ kurulum metodudur; self mevcut nesnedir, number örnek seçimidir.
    def __init__(self, number):
        # QWidget altyapısını başlatır.
        super().__init__()
        # Başlığı seçilen örneğe göre ayarlar.
        self.setWindowTitle(f"Örnek {number}")
        # Pencereye dikey yerleşim bağlar.
        layout = QVBoxLayout(self)
        if number == "1":
            # Gerilim girişi ve kontrol düğmesi oluşturur.
            self.voltage = QDoubleSpinBox()
            # Alt ve üst sınır, simülasyonun giriş aralığıdır.
            self.voltage.setRange(0, 15)
            # Sayının yanına birim ekler.
            self.voltage.setSuffix(" V")
            # Başlangıç değerini ayarlar.
            self.voltage.setValue(5)
            button = QPushButton("Değeri kontrol et")
            # Giriş alanını yerleşime ekler.
            layout.addWidget(self.voltage)
            # Tıklama kontrol metodunu çağırır.
            button.clicked.connect(self.check)
        else:
            # Ayrıntılı hata penceresini açacak düğme oluşturur.
            button = QPushButton("Simüle edilmiş hata")
            # Tıklamayı hata metoduna bağlar.
            button.clicked.connect(self.details)
        # Düğmeyi yerleşime ekler.
        layout.addWidget(button)

    def check(self):
        # value() mevcut ondalıklı giriş değerini döndürür.
        voltage = self.voltage.value()
        if voltage > 5.5:
            # parent, başlık, mesaj: uyarı kutusu; varsayılan OK.
            QMessageBox.warning(self, "Uyarı", "Eğitim sınırı 5.5 V aşıldı.")
        else:
            # Aynı parametrelerle normal bilgi kutusu gösterir.
            QMessageBox.information(self, "Bilgi", "Değer eğitim sınırında.")

    def details(self):
        # parent olarak pencereyi vererek mesaj nesnesi oluşturur.
        box = QMessageBox(self)
        # Hata simgesini seçer.
        box.setIcon(QMessageBox.Critical)
        # Başlık ve ana mesajı belirler.
        box.setWindowTitle("Simülasyon hatası")
        box.setText("Ölçüm okunamadı.")
        # Ana mesajı tamamlayan kısa açıklama ekler.
        box.setInformativeText("Bu hata gerçek donanımdan gelmiyor.")
        # Açılabilir ayrıntılar bölümünü ekler.
        box.setDetailedText("SIM-01: Örnek veri bulunamadı.")
        # Yalnızca OK düğmesini gösterir.
        box.setStandardButtons(QMessageBox.Ok)
        # Enter için varsayılan düğmeyi seçer.
        box.setDefaultButton(QMessageBox.Ok)
        # Modal kutuyu çalıştırır; kapanınca standart düğme kodu döner.
        box.exec_()


if __name__ == "__main__":
    # sys.argv[1] kullanıcı tarafından verilen örnek numarasıdır.
    number = sys.argv[1] if len(sys.argv) > 1 else "1"
    if number not in ("1", "2"):
        # Geçersiz seçimde açıklamayla çıkar.
        sys.exit("Örnek numarası 1 veya 2 olmalı.")
    # Qt'ye komut satırı argümanlarını iletir.
    app = QApplication(sys.argv)
    window = Examples(number)
    # Pencereyi gösterir.
    window.show()
    # Olay döngüsü kapanana kadar çalışır; çıkış kodu iletilir.
    sys.exit(app.exec_())
