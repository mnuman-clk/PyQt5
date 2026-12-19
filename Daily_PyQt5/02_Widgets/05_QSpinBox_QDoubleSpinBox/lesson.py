# sys: komut satırı argümanlarını ve uygulamanın çıkış kodunu yönetir.
import sys

# QtWidgets: masaüstü arayüzü oluşturmak için kullanılır.
# QApplication olay döngüsünü, QWidget pencereyi, QLabel bilgi metnini sağlar.
# QSpinBox tam sayı, QDoubleSpinBox ondalıklı sayı girişi sağlar.
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QSpinBox, QDoubleSpinBox


class Panel(QWidget):
    # __init__ nesne kurulurken çalışır; self bu pencereyi temsil eder.
    def __init__(self):
        # Üst sınıfın pencere altyapısını başlatır.
        super().__init__()
        # Başlık ve başlangıç boyutu (genişlik, yükseklik).
        self.setWindowTitle("Sayısal giriş")
        self.resize(360, 180)
        # QLabel(metin, parent) açıklama metnini pencereye bağlar.
        label = QLabel("Örnek sayısı / Gerilim", self)
        # setGeometry(x, y, genişlik, yükseklik) konum ve boyutu belirler.
        label.setGeometry(20, 15, 320, 25)
        # QSpinBox(parent) tam sayı girişini pencereye ekler.
        self.samples = QSpinBox(self)
        self.samples.setGeometry(20, 50, 140, 30)
        # setRange(min, max) geçerli değer aralığını sınırlar.
        self.samples.setRange(1, 100)
        # setSingleStep(adım) ok tuşlarının artış miktarını belirler.
        self.samples.setSingleStep(5)
        # setValue(değer) başlangıç değerini atar.
        self.samples.setValue(10)
        # QDoubleSpinBox(parent) ondalıklı giriş oluşturur.
        self.voltage = QDoubleSpinBox(self)
        self.voltage.setGeometry(180, 50, 140, 30)
        # setDecimals(n) ondalık basamak sayısını ve yuvarlamayı belirler.
        self.voltage.setDecimals(2)
        self.voltage.setRange(0.0, 12.0)
        self.voltage.setSingleStep(0.25)
        # setSuffix(metin) sayının yanına birim ekler.
        self.voltage.setSuffix(" V")
        self.voltage.setValue(5.0)
        # Sonuç etiketi sinyaller bağlanmadan önce oluşturulur.
        self.result = QLabel("", self)
        self.result.setGeometry(20, 100, 320, 35)
        # valueChanged yeni sayıyı gönderir; connect fonksiyonu bu sinyale bağlar.
        self.samples.valueChanged[int].connect(self.refresh)
        self.voltage.valueChanged[float].connect(self.refresh)
        # Başlangıç değerlerini de ekranda gösterir.
        self.refresh()

    def refresh(self, _changed=None):
        # value() doğrudan int veya float döndürür; metin dönüşümü gerekmez.
        n = self.samples.value()
        v = self.voltage.value()
        # setText(metin) sonuç etiketini günceller.
        self.result.setText(f"{n} örnek | {v:.2f} V")


if __name__ == "__main__":
    # QApplication(sys.argv) komut satırı argümanlarıyla Qt altyapısını kurar.
    app = QApplication(sys.argv)
    window = Panel()
    # show() pencereyi görünür yapar.
    window.show()
    # exec_() olayları işler; sys.exit(kod) çıkış kodunu işletim sistemine iletir.
    sys.exit(app.exec_())
