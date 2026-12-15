# sys: örnek numarasını okumak ve programın çıkış kodunu iletmek için kullanılır.
import sys

# QtWidgets arayüz modülüdür; QApplication olay döngüsünü, QWidget pencereyi sağlar.
# QLabel metin gösterir; QPushButton tıklanabilir komut elemanıdır.
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QPushButton


# QWidget tabanlı ortak pencere, tekrar eden ayarları tek yerde tutar.
class Panel(QWidget):
    # self mevcut nesne, title pencere başlığıdır.
    def __init__(self, title):
        # super().__init__() QWidget altyapısını başlatır.
        super().__init__()
        # setWindowTitle(metin) başlığı belirler.
        self.setWindowTitle(title)
        # setFixedSize(w, h) sabit koordinatların korunmasını sağlar.
        self.setFixedSize(380, 190)
        # QLabel(metin, parent) bilgi yazısını pencereye bağlar.
        self.label = QLabel("Hazır", self)
        # setGeometry(x, y, w, h) etiketin alanını belirler.
        self.label.setGeometry(20, 15, 340, 35)

    def add_button(self, text, x, callback):
        # QPushButton(metin, parent) yeni bir buton oluşturur.
        button = QPushButton(text, self)
        # setGeometry(x, y, w, h) butonu belirtilen yatay konuma koyar.
        button.setGeometry(x, 70, 155, 40)
        # clicked.connect(fonksiyon) tıklamayı ilgili metoda bağlar.
        button.clicked.connect(callback)
        # return oluşturulan butonu çağıran metoda verir.
        return button


# Örnek 1: Etiket değiştirme.
class MessagePanel(Panel):
    def __init__(self):
        # super().__init__(title) ortak pencereyi hazırlar.
        super().__init__("Örnek 1 - Mesaj")
        # add_button(metin, x, fonksiyon) buton oluşturup tıklamayı bağlar.
        self.add_button("Mesaj göster", 20, self.display)

    def display(self):
        # setText(metin) etiketteki yazıyı günceller.
        self.label.setText("Merhaba PyQt5!")


# Örnek 2: Sayacı artırma ve sıfırlama.
class CounterPanel(Panel):
    def __init__(self):
        # super().__init__(title) ortak pencereyi hazırlar.
        super().__init__("Örnek 2 - Sayaç")
        self.count = 0
        # setText(metin) başlangıç sayısını gösterir.
        self.label.setText("Sayaç: 0")
        # add_button(metin, x, fonksiyon) iki ayrı işlem için buton ekler.
        self.add_button("Artır", 20, self.increment)
        self.add_button("Sıfırla", 190, self.reset)

    def increment(self):
        self.count += 1
        # setText(metin) güncel sayıyı f-string ile gösterir.
        self.label.setText(f"Sayaç: {self.count}")

    def reset(self):
        self.count = 0
        # setText(metin) sıfırlanan sayıyı ekrana yansıtır.
        self.label.setText("Sayaç: 0")


# Örnek 3: Tamamen yazılımsal ölçüm simülasyonu; donanım bağlantısı yoktur.
class VoltagePanel(Panel):
    def __init__(self):
        # super().__init__(title) ortak pencereyi hazırlar.
        super().__init__("Örnek 3 - Gerilim simülasyonu")
        self.samples = [4.98, 5.02, 5.00]
        self.index = 0
        # add_button(metin, x, fonksiyon) ölçüm ve sıfırlama komutlarını oluşturur.
        self.measure = self.add_button("Ölçüm al", 20, self.read_sample)
        self.add_button("Sıfırla", 190, self.reset)

    def read_sample(self):
        value = self.samples[self.index]
        self.index += 1
        # setText(metin) örnek değeri iki ondalık basamakla gösterir.
        self.label.setText(f"Gerilim: {value:.2f} V")
        if self.index == len(self.samples):
            # setEnabled(False) veri kalmadığında yeni tıklamaları engeller.
            self.measure.setEnabled(False)

    def reset(self):
        self.index = 0
        # setText(metin) ölçüm durumunu başlangıca döndürür.
        self.label.setText("Hazır")
        # setEnabled(True) ölçüm butonunu yeniden kullanılabilir yapar.
        self.measure.setEnabled(True)


def main():
    # sys.argv[1] kullanıcının seçtiği örnek numarasıdır.
    choice = sys.argv[1] if len(sys.argv) > 1 else "1"
    examples = {"1": MessagePanel, "2": CounterPanel, "3": VoltagePanel}
    if choice not in examples:
        # sys.exit(metin) kullanım hatasını bildirerek programı kapatır.
        sys.exit("Kullanım: python examples.py 1|2|3")
    # QApplication(argümanlar) Qt altyapısını kurar; örnek numarası Qt'ye verilmez.
    app = QApplication([sys.argv[0]])
    # Seçilen sınıfı çağırarak pencere nesnesini oluşturuyoruz.
    window = examples[choice]()
    # show() pencereyi görünür yapar.
    window.show()
    # exec_() olayları işler; sys.exit(kod) çıkış durumunu iletir.
    sys.exit(app.exec_())


# Doğrudan çalıştırmada main fonksiyonu çağrılır.
if __name__ == "__main__":
    main()
