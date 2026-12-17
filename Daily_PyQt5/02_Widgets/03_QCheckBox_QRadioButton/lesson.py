# sys: komut satırı argümanlarını ve uygulamanın çıkış kodunu yönetir.
import sys
# QtWidgets: GUI elemanlarını sağlar; QApplication olayları, QWidget pencereyi yönetir.
# QCheckBox bağımsız seçim, QRadioButton tekli seçim, QLabel sonuç göstermek içindir.
from PyQt5.QtWidgets import QApplication, QWidget, QCheckBox, QRadioButton, QLabel


class Panel(QWidget):
    # __init__ nesne oluşturulurken çalışır; self bu pencereyi temsil eder.
    def __init__(self):
        # super().__init__() QWidget altyapısını kurar.
        super().__init__()
        # setWindowTitle(metin) başlığı, resize(genişlik, yükseklik) boyutu belirler.
        self.setWindowTitle("Ölçüm tercihleri")
        self.resize(440, 240)
        # QCheckBox(metin, parent) bağımsız aç/kapat seçimi oluşturur.
        self.log = QCheckBox("Kayıt seçeneği", self)
        # move(x, y) elemanı pencereye göre konumlandırır.
        self.log.move(20, 20)
        # QRadioButton(metin, parent) aynı üst nesnedeki diğer radyo seçenekleriyle yarışır.
        self.voltage = QRadioButton("Gerilim", self)
        self.current = QRadioButton("Akım", self)
        self.voltage.move(20, 65)
        self.current.move(20, 100)
        # setChecked(bool) başlangıç seçimini belirler.
        self.voltage.setChecked(True)
        # QLabel(metin, parent) sonucu gösterir.
        self.result = QLabel("", self)
        # setGeometry(x, y, genişlik, yükseklik) sonuç alanını ayırır.
        self.result.setGeometry(20, 150, 400, 40)
        # toggled(bool) seçim değişince çalışır; connect fonksiyonu sinyale bağlar.
        for control in (self.log, self.voltage, self.current):
            control.toggled.connect(self.refresh)
        # İlk görüntüyü kullanıcı tıklamadan hazırlarız.
        self.refresh()

    def refresh(self, checked=False):
        # isChecked() seçiliyse True döndürür; checked sinyal argümanı burada gerekli değildir.
        mode = "Gerilim" if self.voltage.isChecked() else "Akım"
        logging = "Açık" if self.log.isChecked() else "Kapalı"
        # setText(metin) etiketi günceller; gerçek ölçüm veya kayıt yapılmaz.
        self.result.setText(f"{mode} | Kayıt tercihi: {logging}")


if __name__ == "__main__":
    # QApplication(sys.argv) Qt altyapısını komut satırı argümanlarıyla kurar.
    app = QApplication(sys.argv)
    window = Panel()
    # show() pencereyi görünür yapar.
    window.show()
    # exec_() olay döngüsünü çalıştırır; sys.exit(kod) çıkış kodunu iletir.
    sys.exit(app.exec_())
