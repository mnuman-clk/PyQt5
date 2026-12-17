# sys: örnek numarasını okumak ve çıkış kodunu iletmek için kullanılır.
import sys
# QtWidgets: QApplication olay yönetimi, QWidget pencere, QLabel sonuç metni sağlar.
# QCheckBox bağımsız seçim, QRadioButton tekli seçim, QButtonGroup mantıksal gruplama sağlar.
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QCheckBox, QRadioButton, QButtonGroup


class Example(QWidget):
    # __init__ pencereyi hazırlar; self nesnenin kendi alanlarına erişir.
    def __init__(self, choice):
        # super() üst sınıfın pencere altyapısını başlatır.
        super().__init__()
        # setWindowTitle(metin) başlığı ve resize(w, h) pencere boyutunu belirler.
        self.setWindowTitle("Seçim örneği " + choice)
        self.resize(520, 300)
        # QLabel(metin, parent) sonuç alanını oluşturur.
        self.result = QLabel("", self)
        # setGeometry(x, y, w, h) metin için yeterli alan ayırır.
        self.result.setGeometry(20, 230, 480, 45)
        self.choice = choice
        if choice == "1":
            # İki bağımsız checkbox aynı anda seçilebilir.
            self.a = QCheckBox("Gerilim kanalı", self)
            self.b = QCheckBox("Akım kanalı", self)
            # move(x, y) elemanları üst üste gelmeyecek şekilde yerleştirir.
            self.a.move(20, 30)
            self.b.move(20, 70)
            # toggled(bool) durum değişikliğini bildirir; connect slotu bağlar.
            self.a.toggled.connect(self.refresh)
            self.b.toggled.connect(self.refresh)
        else:
            # QButtonGroup(parent) görsel olmayan, bağımsız seçim grubu oluşturur.
            self.mode = QButtonGroup(self)
            # setExclusive(True) grupta yalnızca bir seçime izin verir.
            self.mode.setExclusive(True)
            self.add_radio(self.mode, "DC", 1, 20, 30)
            self.add_radio(self.mode, "AC", 2, 20, 65)
            # button(id) ilgili butonu döndürür; setChecked(True) varsayılanı seçer.
            self.mode.button(1).setChecked(True)
            if choice == "3":
                # İkinci grup aynı pencere içinde ilk gruptan bağımsızdır.
                self.rate = QButtonGroup(self)
                self.rate.setExclusive(True)
                self.add_radio(self.rate, "1 Hz", 1, 240, 30)
                self.add_radio(self.rate, "10 Hz", 10, 240, 65)
                self.rate.button(1).setChecked(True)
        # Tüm kontroller hazırlandıktan sonra sinyalleri bağlarız.
        if choice != "1":
            # buttons() gruptaki butonların listesini döndürür.
            groups = [self.mode] if choice == "2" else [self.mode, self.rate]
            for group in groups:
                for button in group.buttons():
                    button.toggled.connect(self.refresh)
        self.refresh()

    def add_radio(self, group, text, ident, x, y):
        # QRadioButton(metin, parent) seçilebilir bir radyo butonu oluşturur.
        button = QRadioButton(text, self)
        # move(x, y) konumu belirler.
        button.move(x, y)
        # addButton(buton, id) butonu gruba ekler ve sayısal kimlik atar.
        group.addButton(button, ident)

    def refresh(self, checked=False):
        if self.choice == "1":
            # isChecked() bağımsız seçimlerin bool durumunu verir.
            message = f"Gerilim: {self.a.isChecked()} | Akım: {self.b.isChecked()}"
        else:
            # checkedId() seçili butonun kimliğini verir; seçim yoksa -1 döner.
            mode = {1: "DC", 2: "AC"}.get(self.mode.checkedId(), "Seçilmedi")
            message = "Mod: " + mode
            if self.choice == "3":
                message += f" | Örnekleme tercihi: {self.rate.checkedId()} Hz"
        # setText(metin) sonucu ekrana yazar; donanım kontrolü yapılmaz.
        self.result.setText(message)


if __name__ == "__main__":
    # sys.argv[1] ilk kullanıcı argümanıdır; yoksa örnek 1 seçilir.
    choice = sys.argv[1] if len(sys.argv) > 1 else "1"
    if choice not in ("1", "2", "3"):
        # sys.exit(metin) hata mesajıyla programı kapatır.
        sys.exit("Kullanım: python examples.py 1|2|3")
    # QApplication Qt olay altyapısını kurar; örnek numarasını Qt'ye vermeyiz.
    app = QApplication([sys.argv[0]])
    window = Example(choice)
    # show() pencereyi gösterir; exec_() olayları işler.
    window.show()
    sys.exit(app.exec_())
