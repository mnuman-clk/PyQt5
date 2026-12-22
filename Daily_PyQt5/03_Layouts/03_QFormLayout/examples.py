# sys: örnek seçimini ve çıkış kodunu yönetir.
import sys
# Qt: hizalama bayraklarını kullanmak için içe aktarılır.
from PyQt5.QtCore import Qt
# QApplication olayları işler, QWidget pencereyi, QFormLayout formu kurar.
# QLineEdit metin, QDoubleSpinBox ondalıklı sayı alır; QLabel bilgi gösterir.
# QPushButton tıklama alır, QHBoxLayout düğmeleri yan yana yerleştirir.
from PyQt5.QtWidgets import (
    QApplication, QWidget, QFormLayout, QLineEdit, QDoubleSpinBox,
    QLabel, QPushButton, QHBoxLayout
)


def example_1():
    # QWidget bağımsız pencere; QFormLayout etiket-alan çiftlerini yönetir.
    window = QWidget()
    window.setWindowTitle("Satır ekleme")
    form = QFormLayout(window)
    # QLineEdit başlangıç metnini alır; addRow sona yeni satır ekler.
    form.addRow("Cihaz:", QLineEdit("Sensör"))
    form.addRow("Kanal:", QLineEdit("A"))
    # insertRow(index, etiket, alan) sıfır tabanlı konuma satır ekler.
    form.insertRow(1, "Seri no:", QLineEdit("001"))
    # rowCount() mevcut satır sayısını döndürür; QLabel sonucu gösterir.
    form.addRow(QLabel(f"Alan satırı: {form.rowCount()}"))
    return window


def example_2():
    # Pencere ve ana form oluşturulur.
    window = QWidget()
    window.setWindowTitle("Dar pencere deneyi")
    form = QFormLayout(window)
    # Qt.AlignRight etiketleri sağa hizalar.
    form.setLabelAlignment(Qt.AlignRight)
    # WrapLongRows uzun satırların dar alanda bölünmesine izin verir.
    form.setRowWrapPolicy(QFormLayout.WrapLongRows)
    # AllNonFixedFieldsGrow esnek alanların yatay büyümesini sağlar.
    form.setFieldGrowthPolicy(QFormLayout.AllNonFixedFieldsGrow)
    # addRow etiket ile giriş alanını eşleştirir.
    form.addRow("Laboratuvar cihazının açıklaması:", QLineEdit("DC ölçüm"))
    form.addRow("Kanal:", QLineEdit("A"))
    # resize başlangıç genişliği ve yüksekliğini ayarlar.
    window.resize(460, 160)
    return window


def example_3():
    # Form içinde iki sayısal giriş ve sonuç alanı oluşturulur.
    window = QWidget()
    window.setWindowTitle("Simüle güç hesabı")
    form = QFormLayout(window)
    # QDoubleSpinBox ondalıklı değer alır.
    voltage = QDoubleSpinBox()
    current = QDoubleSpinBox()
    # setDecimals hassasiyeti, setRange sınırları, setSuffix birimi belirler.
    voltage.setDecimals(2)
    voltage.setRange(0, 24)
    voltage.setSuffix(" V")
    voltage.setValue(5)
    current.setDecimals(3)
    current.setRange(0, 5)
    current.setSuffix(" A")
    current.setValue(0.02)
    # QLabel hesap sonucunu gösterecek.
    result = QLabel("-- W")
    form.addRow("Gerilim:", voltage)
    form.addRow("Akım:", current)
    form.addRow("Güç:", result)
    # QHBoxLayout düğmeleri aynı satırda tutar.
    buttons = QHBoxLayout()
    calculate = QPushButton("Hesapla")
    reset = QPushButton("Sıfırla")
    # addWidget düğmeleri yatay yerleşime ekler.
    buttons.addWidget(calculate)
    buttons.addWidget(reset)
    # addRow(layout) alt yerleşimi iki sütun boyunca ekler.
    form.addRow(buttons)

    def update():
        # value() sayısal değerleri döndürür; P=V*I ile watt hesaplanır.
        result.setText(f"{voltage.value() * current.value():.3f} W")

    def clear():
        # setValue girişleri sıfırlar; update sonucu yeniden hesaplar.
        voltage.setValue(0)
        current.setValue(0)
        update()

    # clicked.connect tıklama sinyalini ilgili fonksiyona bağlar.
    calculate.clicked.connect(update)
    reset.clicked.connect(clear)
    return window


if __name__ == "__main__":
    # sys.argv[1] örnek numarasıdır; verilmezse 1 seçilir.
    choice = sys.argv[1] if len(sys.argv) > 1 else "1"
    examples = {"1": example_1, "2": example_2, "3": example_3}
    if choice not in examples:
        # sys.exit(metin) kullanım hatasını bildirir.
        sys.exit("Kullanım: python examples.py 1|2|3")
    # QApplication argüman listesini alarak Qt altyapısını başlatır.
    app = QApplication([sys.argv[0]])
    window = examples[choice]()
    # show pencereyi gösterir; exec_ olay döngüsünü başlatır.
    window.show()
    sys.exit(app.exec_())
