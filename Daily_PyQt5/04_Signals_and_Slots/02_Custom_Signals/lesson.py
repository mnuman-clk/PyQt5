# sys: Komut satırı argümanları ve çıkış kodu için.
import sys
# QObject: Qt nesne altyapısı; pyqtSignal: özel sinyal; pyqtSlot: tipli slot.
from PyQt5.QtCore import QObject, pyqtSignal, pyqtSlot
# QApplication: olay döngüsü; QWidget: pencere; QLabel: gösterge.
# QPushButton: tıklama düğmesi; QVBoxLayout: dikey yerleşim.
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QPushButton, QVBoxLayout


class Sensor(QObject):
    # Sınıf niteliği olarak tek float taşıyan sinyal tanımlanır.
    measurement = pyqtSignal(float)

    # Parametresiz slot, düğmenin checked argümanını kullanmaz.
    @pyqtSlot()
    def sample(self):
        # self mevcut sensör nesnesidir; emit ölçümü alıcılara gönderir.
        self.measurement.emit(5.0)


class Window(QWidget):
    # __init__ nesne oluşturulurken çalışır; self mevcut penceredir.
    def __init__(self):
        # Üst sınıfın Qt pencere altyapısını başlatır.
        super().__init__()
        # Pencere başlığını metin olarak belirler.
        self.setWindowTitle("Sensör paneli")
        # Parent self: sensörün yaşam döngüsünü pencereye bağlar.
        self.sensor = Sensor(self)
        # Başlangıç durumunu gösteren etiket oluşturur.
        self.result = QLabel("Ölçüm bekleniyor")
        # Kullanıcıya örnek alma düğmesi sunar.
        button = QPushButton("Örnek al")
        # Parent pencere üzerinde dikey yerleşim oluşturur.
        layout = QVBoxLayout(self)
        # Etiketi ve düğmeyi sırayla yerleşime ekler.
        layout.addWidget(self.result)
        layout.addWidget(button)
        # Tıklama sinyalini çağrılabilir metoda bağlar.
        button.clicked.connect(self.sensor.sample)
        # Ölçüm sinyalini arayüzdeki alıcıya bağlar.
        self.sensor.measurement.connect(self.update_display)

    # Float argümanı alan Qt slotu kaydeder.
    @pyqtSlot(float)
    def update_display(self, voltage):
        # Etiket metnini iki ondalık basamakla günceller.
        self.result.setText(f"{voltage:.2f} V")


if __name__ == "__main__":
    # sys.argv komut satırı argümanlarını Qt'ye aktarır.
    app = QApplication(sys.argv)
    # Pencereyi oluşturup referansını saklar.
    window = Window()
    # Pencereyi görünür yapar.
    window.show()
    # exec_ olay döngüsünü çalıştırır; sys.exit çıkış kodunu iletir.
    sys.exit(app.exec_())
