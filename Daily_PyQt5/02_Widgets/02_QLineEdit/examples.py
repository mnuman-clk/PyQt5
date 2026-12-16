# sys: örnek seçimini okumak ve çıkış kodunu iletmek için.
import sys
# math: isfinite ile sonsuz ve NaN sayıları reddetmek için.
import math
# QtWidgets: QApplication olay döngüsü, QWidget pencere, QLineEdit giriş,
# QLabel çıktı ve QPushButton hesaplama komutu için kullanılır.
from PyQt5.QtWidgets import QApplication, QWidget, QLineEdit, QLabel, QPushButton


# Yardımcı fonksiyonlar tekrar eden yerleştirme kodunu azaltır.
def entry(parent, hint, y):
    # QLineEdit(parent) giriş oluşturur; parent pencerenin sahibidir.
    field = QLineEdit(parent)
    # setGeometry(x, y, genişlik, yükseklik) konum ve boyutu belirler.
    field.setGeometry(20, y, 420, 30)
    # setPlaceholderText(str) boş alanın ipucunu belirler.
    field.setPlaceholderText(hint)
    return field


def output(parent, message, y):
    # QLabel(metin, parent) sonuç göstermek için etiket oluşturur.
    label = QLabel(message, parent)
    label.setGeometry(20, y, 420, 40)
    return label


def button(parent, caption, y, action):
    # QPushButton(metin, parent) komut butonu oluşturur.
    control = QPushButton(caption, parent)
    control.setGeometry(20, y, 420, 30)
    # connect(action) tıklamada verilen fonksiyonu çalıştırır.
    control.clicked.connect(action)
    return control


class Counter(QWidget):
    # self mevcut pencere; __init__ kurulum, super üst sınıfı başlatır.
    def __init__(self):
        super().__init__()
        # setWindowTitle(str) başlığı, setFixedSize(w,h) boyutu ayarlar.
        self.setWindowTitle("1 - Karakter sayacı")
        self.setFixedSize(460, 140)
        self.field = entry(self, "Bir metin yaz", 20)
        self.result = output(self, "0 karakter", 65)
        # textChanged yeni metni parametre olarak update_count fonksiyonuna yollar.
        self.field.textChanged.connect(self.update_count)

    def update_count(self, text):
        # len(str) karakter sayısını verir; setText(str) sonucu ekrana yazar.
        self.result.setText(f"{len(text)} karakter")


class DeviceLabel(QWidget):
    def __init__(self):
        # super().__init__() QWidget altyapısını kurar; self mevcut nesnedir.
        super().__init__()
        self.setWindowTitle("2 - Cihaz etiketi")
        self.setFixedSize(460, 210)
        self.name = entry(self, "Cihaz adı", 20)
        self.channel = entry(self, "Kanal adı", 60)
        self.result = output(self, "Bekleniyor", 150)
        self.submit = button(self, "Etiket oluştur", 105, self.make_label)

    def make_label(self):
        # text() giriş değerini str olarak verir; strip() kenar boşluklarını siler.
        name = self.name.text().strip()
        channel = self.channel.text().strip()
        # setText(str) iki girişten oluşan sonucu gösterir.
        self.result.setText(f"{name} / {channel}" if name and channel else "İki alanı da doldur.")


class OhmPanel(QWidget):
    def __init__(self):
        # Üst sınıf kurucusu pencereyi hazırlar.
        super().__init__()
        self.setWindowTitle("3 - Ohm kanunu")
        self.setFixedSize(460, 210)
        self.voltage = entry(self, "Gerilim (V)", 20)
        self.resistance = entry(self, "Direnç (ohm)", 60)
        self.result = output(self, "Akım: --", 150)
        self.submit = button(self, "Akımı hesapla", 105, self.calculate)

    def calculate(self):
        try:
            # text() str verir; replace(eski,yeni) virgülü noktaya çevirir.
            # float(str) metni ondalıklı sayıya dönüştürür.
            voltage = float(self.voltage.text().replace(",", "."))
            resistance = float(self.resistance.text().replace(",", "."))
        except ValueError:
            # Sayıya çevrilemeyen metin uygulamayı çökertmek yerine uyarı üretir.
            self.result.setText("Geçerli bir sayı gir.")
            return
        # isfinite(sayı) NaN ve sonsuzluk için False döndürür.
        if not math.isfinite(voltage) or not math.isfinite(resistance) or resistance <= 0:
            self.result.setText("Sonlu değer ve pozitif direnç gir.")
            return
        current = voltage / resistance
        if not math.isfinite(current):
            self.result.setText("Sonuç sayı aralığını aşıyor.")
            return
        # .6g biçimi sonucu en fazla altı anlamlı basamakla gösterir.
        self.result.setText(f"Akım: {current:.6g} A")


def main():
    # sys.argv[1] örnek numarasıdır; verilmezse 1 seçilir.
    choice = sys.argv[1] if len(sys.argv) > 1 else "1"
    examples = {"1": Counter, "2": DeviceLabel, "3": OhmPanel}
    if choice not in examples:
        # sys.exit(metin) hata mesajıyla programı sonlandırır.
        sys.exit("Kullanım: python examples.py 1|2|3")
    # QApplication yalnızca program adını alır; örnek seçimi Qt'ye aktarılmaz.
    app = QApplication([sys.argv[0]])
    window = examples[choice]()
    # show() pencereyi açar; exec_() olay döngüsünü başlatır.
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
