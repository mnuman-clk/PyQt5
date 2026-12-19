# sys: komut satırı argümanlarını ve uygulamanın çıkış kodunu yönetir.
import sys

# QtWidgets: masaüstü arayüzü oluşturmak için kullanılır.
# QApplication olay döngüsünü, QWidget pencereyi, QLabel bilgi metnini sağlar.
# QSpinBox tam sayı, QDoubleSpinBox ondalıklı sayı girişi sağlar.
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QSpinBox, QDoubleSpinBox


class Example(QWidget):
    # self pencere nesnesidir; choice hangi örneğin açılacağını belirler.
    def __init__(self, choice):
        # QWidget kurucusu pencere altyapısını hazırlar.
        super().__init__()
        # setWindowTitle(metin) başlığı, resize(w,h) boyutu ayarlar.
        self.setWindowTitle("SpinBox örnek " + choice)
        self.resize(420, 210)
        self.choice = choice
        # QLabel(metin,parent) sonuç metnini pencereye ekler.
        self.result = QLabel("", self)
        # setGeometry(x,y,w,h) elemanı pencere içinde konumlandırır.
        self.result.setGeometry(20, 145, 380, 40)
        if choice == "1":
            # QSpinBox tam sayı örnek sayısı seçtirir.
            self.a = QSpinBox(self)
            self.a.setGeometry(20, 25, 180, 35)
            # setRange(min,max) sınırları, setSingleStep(adım) ok artışını belirler.
            self.a.setRange(1, 500)
            self.a.setSingleStep(10)
            # setSuffix(metin) birim, setValue(değer) başlangıç sayısı ekler.
            self.a.setSuffix(" örnek")
            self.a.setValue(50)
            # Sayı değiştiğinde refresh çağrılır.
            self.a.valueChanged[int].connect(self.refresh)
        else:
            # QDoubleSpinBox ondalıklı gerilim girişi sağlar.
            self.a = QDoubleSpinBox(self)
            self.a.setGeometry(20, 25, 180, 35)
            # setDecimals(n) hassasiyeti belirler; aralık bundan sonra ayarlanır.
            self.a.setDecimals(2)
            self.a.setRange(0.0, 24.0)
            self.a.setSingleStep(0.25)
            self.a.setSuffix(" V")
            self.a.setValue(5.0)
            self.a.valueChanged[float].connect(self.refresh)
            if choice == "3":
                # İkinci sayısal kutu pozitif direnç seçtirir; sıfıra bölme önlenir.
                self.b = QSpinBox(self)
                self.b.setGeometry(20, 80, 180, 35)
                self.b.setRange(1, 100000)
                self.b.setSingleStep(100)
                self.b.setSuffix(" Ω")
                self.b.setValue(1000)
                # Direnç değiştiğinde de sonuç yeniden hesaplanır.
                self.b.valueChanged[int].connect(self.refresh)
        # İlk değerler ayarlandıktan sonra sonucu hesaplar.
        self.refresh()

    def refresh(self, _changed=None):
        # value() kutunun sayısal değerini döndürür.
        a = self.a.value()
        if self.choice == "1":
            message = f"Toplam örnek: {a}"
        elif self.choice == "2":
            message = f"Gerilim: {a:.2f} V = {a * 1000:.0f} mV"
        else:
            # Ohm kanunu: I = V/R; amperi mA birimine çeviririz.
            r = self.b.value()
            message = f"Akım: {1000 * a / r:.3f} mA"
        # setText(metin) hesaplanan sonucu ekranda gösterir.
        self.result.setText(message)


if __name__ == "__main__":
    # sys.argv[1] ilk kullanıcı argümanıdır; yoksa örnek 1 açılır.
    choice = sys.argv[1] if len(sys.argv) > 1 else "1"
    if choice not in ("1", "2", "3"):
        # sys.exit(metin) kullanım mesajıyla hata kodu döndürür.
        sys.exit("Kullanım: python examples.py 1|2|3")
    # Qt'ye örnek numarası yerine yalnızca program adını veririz.
    app = QApplication([sys.argv[0]])
    window = Example(choice)
    # show() pencereyi açar; exec_() olay döngüsünü çalıştırır.
    window.show()
    sys.exit(app.exec_())
