# sys: komut satırı argümanlarını ve programın çıkış kodunu yönetir.
import sys
# QApplication olay döngüsünü, QWidget pencereyi, QFormLayout form yerleşimini sağlar.
# QLineEdit metin, QSpinBox tam sayı alır; QLabel sonuç gösterir, QPushButton komut alır.
from PyQt5.QtWidgets import (
    QApplication, QWidget, QFormLayout, QLineEdit, QSpinBox, QLabel, QPushButton
)


class DeviceForm(QWidget):
    # __init__ nesne oluşturulunca çalışır; self mevcut pencereyi temsil eder.
    def __init__(self):
        # Üst sınıfın pencere altyapısını başlatır.
        super().__init__()
        # Pencerenin başlığını ve başlangıç boyutunu ayarlar.
        self.setWindowTitle("Cihaz ayarları")
        self.resize(420, 220)
        # Parent olarak self verildiğinde form pencereye doğrudan bağlanır.
        form = QFormLayout(self)
        # Büyümeye izin veren girişlerin boş alanı kullanmasını sağlar.
        form.setFieldGrowthPolicy(QFormLayout.AllNonFixedFieldsGrow)
        # Dar pencerede uzun etiket-alan çiftlerinin alt alta geçmesini sağlar.
        form.setRowWrapPolicy(QFormLayout.WrapLongRows)
        # Cihaz adını metin olarak alır.
        self.name = QLineEdit("Sensör-01")
        # Frekansı tam sayı olarak alır; sınırlar Hz cinsindendir.
        self.rate = QSpinBox()
        self.rate.setRange(1, 1000)
        # Sayıya birim ekler ve başlangıç değerini belirler.
        self.rate.setSuffix(" Hz")
        self.rate.setValue(10)
        # addRow(metin, widget) etiketi otomatik oluşturup alanla eşleştirir.
        form.addRow("&Cihaz adı:", self.name)
        form.addRow("&Frekans:", self.rate)
        # Buton kullanıcıdan onay alır; tek argümanlı addRow iki sütunu kaplar.
        apply = QPushButton("Özeti göster")
        form.addRow(apply)
        # QLabel sonucu göstermek için kullanılır.
        self.result = QLabel("Bekleniyor")
        form.addRow(self.result)
        # clicked sinyali tıklama anında summarize fonksiyonunu çağırır.
        apply.clicked.connect(self.summarize)

    def summarize(self):
        # text() metni, strip() kenar boşlukları temizlenmiş metni döndürür.
        name = self.name.text().strip()
        # value() frekansı int olarak verir; setText etiketi günceller.
        self.result.setText(f"{name or 'Adsız'} | {self.rate.value()} Hz")


if __name__ == "__main__":
    # sys.argv argüman listesidir; QApplication Qt altyapısını kurar.
    app = QApplication(sys.argv)
    window = DeviceForm()
    # show pencereyi görünür yapar.
    window.show()
    # exec_ olay döngüsünü çalıştırır; sys.exit çıkış kodunu işletim sistemine verir.
    sys.exit(app.exec_())
