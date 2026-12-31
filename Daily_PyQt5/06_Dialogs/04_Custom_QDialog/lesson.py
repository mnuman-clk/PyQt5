# AI destekli özgün eğitim örneği.
# sys: komut satırı argümanları ve çıkış kodu için.
import sys
# QApplication olay döngüsü; QWidget ana pencere; QDialog özel diyalog.
# QDialogButtonBox standart düğmeler; QFormLayout etiketli alanlar.
# QVBoxLayout dikey yerleşim; QLabel gösterge; QPushButton komut.
# QDoubleSpinBox ondalıklı giriş; QSpinBox tam sayı girişi.
from PyQt5.QtWidgets import (
    QApplication, QWidget, QDialog, QDialogButtonBox, QFormLayout,
    QVBoxLayout, QLabel, QPushButton, QDoubleSpinBox, QSpinBox
)


class SettingsDialog(QDialog):
    # __init__ nesneyi hazırlar; self bu diyalogdur.
    def __init__(self, voltage, samples, parent=None):
        # super ana sınıfı başlatır; parent sahip penceredir.
        super().__init__(parent)
        # Başlık metnini belirler.
        self.setWindowTitle("Ölçüm ayarları")
        # Form yerleşimini diyaloga bağlar.
        form = QFormLayout(self)
        # Ondalıklı gerilim alanı oluşturur.
        self.voltage = QDoubleSpinBox()
        # Alt ve üst sınır, ardından basamak sayısı ve başlangıç değeri.
        self.voltage.setRange(0.0, 24.0)
        self.voltage.setDecimals(2)
        self.voltage.setValue(voltage)
        # Tam sayı örnek sayısı alanı oluşturur.
        self.samples = QSpinBox()
        # Geçerli aralık ve başlangıç değeri.
        self.samples.setRange(1, 100)
        self.samples.setValue(samples)
        # addRow etiket ve giriş alanını yan yana ekler.
        form.addRow("Referans (V)", self.voltage)
        form.addRow("Örnek sayısı", self.samples)
        # Bitwise OR iki standart düğmeyi birlikte oluşturur.
        buttons = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        # Onay ve iptal sinyallerini diyalogun sonuç metotlarına bağlar.
        buttons.accepted.connect(self.accept)
        buttons.rejected.connect(self.reject)
        # Düğme kutusunu tam genişlikte ekler.
        form.addRow(buttons)

    def values(self):
        # value() alanlardaki güncel sayıları döndürür.
        return self.voltage.value(), self.samples.value()


class Window(QWidget):
    def __init__(self):
        # QWidget altyapısını başlatır.
        super().__init__()
        self.voltage, self.samples = 5.0, 10
        # Ana pencere için dikey yerleşim.
        layout = QVBoxLayout(self)
        # Sonuç etiketi ve ayar düğmesi.
        self.label = QLabel("5.00 V / 10 örnek")
        button = QPushButton("Ayarları düzenle")
        # Widget'ları yerleşime ekler.
        layout.addWidget(self.label)
        layout.addWidget(button)
        # Tıklama sinyali ayar metodunu çağırır.
        button.clicked.connect(self.edit)

    def edit(self):
        # Mevcut değerlerin kopyasıyla geçici diyalog oluşturur.
        dialog = SettingsDialog(self.voltage, self.samples, self)
        # exec_ modal olay döngüsünü çalıştırır ve sonuç kodunu döndürür.
        if dialog.exec_() == QDialog.Accepted:
            self.voltage, self.samples = dialog.values()
            # Yalnızca onay sonrası göstergeyi günceller.
            self.label.setText(f"{self.voltage:.2f} V / {self.samples} örnek")


if __name__ == "__main__":
    # sys.argv Qt'ye komut satırı seçeneklerini iletir.
    app = QApplication(sys.argv)
    window = Window()
    # Ana pencereyi görünür yapar.
    window.show()
    # Olay döngüsünü başlatır, çıkış kodunu işletim sistemine verir.
    sys.exit(app.exec_())
