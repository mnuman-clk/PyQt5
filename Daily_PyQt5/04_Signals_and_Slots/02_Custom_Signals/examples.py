# sys: Örnek numarasını ve çıkış kodunu yönetir.
import sys
# QObject: nesne altyapısı; pyqtSignal: sinyal; pyqtSlot: slot.
# QCoreApplication: GUI olmadan Qt uygulaması oluşturur.
from PyQt5.QtCore import QObject, pyqtSignal, pyqtSlot, QCoreApplication


class Sensor(QObject):
    # Tek float taşıyan sinyal.
    voltage_ready = pyqtSignal(float)
    # Kanal adı ve float taşıyan sinyal.
    channel_ready = pyqtSignal(str, float)

    def example_one(self):
        # self mevcut sensördür; emit tek ölçümü gönderir.
        self.voltage_ready.emit(5.0)

    def example_two(self):
        # emit kanal adı ve ölçümü aynı anda gönderir.
        self.channel_ready.emit("Kanal A", 12.0)


class Receiver(QObject):
    # Tek float alan slot kaydedilir.
    @pyqtSlot(float)
    def show_voltage(self, voltage):
        print(f"Gerilim: {voltage:.2f} V")

    # İki argüman alan slot kaydedilir.
    @pyqtSlot(str, float)
    def show_channel(self, channel, voltage):
        print(f"{channel}: {voltage:.2f} V")

    # Aynı imzaya sahip ikinci slot kaydedilir.
    @pyqtSlot(str, float)
    def check_voltage(self, channel, voltage):
        print(f"{channel}: {'Yüksek' if voltage > 10 else 'Normal'}")


if __name__ == "__main__":
    # sys.argv komut satırı argümanlarını içerir.
    example = sys.argv[1] if len(sys.argv) > 1 else "1"
    # GUI gerekmeyen Qt uygulaması oluşturur.
    app = QCoreApplication(sys.argv)
    # Gönderici ve alıcı nesnelerini oluşturur.
    sensor = Sensor()
    receiver = Receiver()
    # Tek değerli sinyali alıcı metoda bağlar.
    sensor.voltage_ready.connect(receiver.show_voltage)
    # İki değerli sinyali iki farklı alıcı metoda bağlar.
    sensor.channel_ready.connect(receiver.show_channel)
    sensor.channel_ready.connect(receiver.check_voltage)
    if example == "1":
        sensor.example_one()
    elif example == "2":
        sensor.example_two()
    else:
        # Geçersiz seçimde hata mesajıyla çıkar.
        sys.exit("Örnek numarası 1 veya 2 olmalı.")
    # Aynı thread'deki doğrudan bağlantılar eşzamanlıdır;
    # bu konsol örneklerinde exec_ gerekmez.
