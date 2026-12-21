# sys: örnek seçimini ve program çıkışını yönetir.
import sys
# QtWidgets: QApplication olay döngüsünü, QWidget pencereyi sağlar.
# QGridLayout yerleşimi, QLabel metni, QPushButton tıklamayı yönetir.
# QDoubleSpinBox ondalıklı sayısal giriş sağlar.
from PyQt5.QtWidgets import (
    QApplication, QWidget, QGridLayout, QLabel, QPushButton, QDoubleSpinBox
)


def example_1():
    # QWidget bağımsız pencere oluşturur; setWindowTitle başlığını ayarlar.
    window = QWidget()
    window.setWindowTitle("Kanal matrisi")
    # QGridLayout(parent) pencereye satır-sütun düzeni kurar.
    grid = QGridLayout(window)
    # range(2) iki satır, range(3) üç sütun üretir; indeksler sıfırdan başlar.
    for row in range(2):
        for col in range(3):
            # QLabel hücre koordinatını gösterir; addWidget konumu belirler.
            grid.addWidget(QLabel(f"Kanal {row * 3 + col + 1}"), row, col)
    return window


def example_2():
    # QWidget pencereyi, QGridLayout onun hücre düzenini oluşturur.
    window = QWidget()
    window.setWindowTitle("Birleşik hücreler")
    grid = QGridLayout(window)
    # QLabel başlık gösterir; 1 satır ve 3 sütun kaplar.
    grid.addWidget(QLabel("Laboratuvar paneli"), 0, 0, 1, 3)
    # Sol etiket iki satır boyunca uzanır (rowSpan=2, columnSpan=1).
    grid.addWidget(QLabel("Referans: 5 V"), 1, 0, 2, 1)
    # Kalan hücrelere ayrı bilgi etiketleri ekle.
    for row, col, text in [(1, 1, "A: 4.98 V"), (1, 2, "B: 5.01 V"),
                           (2, 1, "C: 5.00 V"), (2, 2, "D: 4.99 V")]:
        grid.addWidget(QLabel(text), row, col)
    # Sütun 1 ve 2'ye eşit büyüme ağırlığı ver.
    grid.setColumnStretch(1, 1)
    grid.setColumnStretch(2, 1)
    # Satır 1 ve 2'nin göreli büyüme ağırlığını ayarla.
    grid.setRowStretch(1, 1)
    grid.setRowStretch(2, 2)
    return window


def example_3():
    # QWidget pencereyi oluşturur; grid satır ve sütunları yönetir.
    window = QWidget()
    window.setWindowTitle("Ohm kanunu")
    grid = QGridLayout(window)
    # QDoubleSpinBox sayısal giriş sağlar; setRange alt ve üst sınırı belirler.
    voltage = QDoubleSpinBox()
    voltage.setRange(0, 24)
    resistance = QDoubleSpinBox()
    resistance.setRange(1, 10000)
    # setValue başlangıç değerini, setSuffix görüntülenen birimi belirler.
    voltage.setValue(5)
    voltage.setSuffix(" V")
    resistance.setValue(1000)
    resistance.setSuffix(" Ω")
    # QLabel sonucu, QPushButton hesaplama komutunu gösterir.
    result = QLabel("Akım: --")
    calculate = QPushButton("Hesapla")
    # addWidget ile etiket ve girişleri karşılıklı hücrelere yerleştir.
    grid.addWidget(QLabel("Gerilim"), 0, 0)
    grid.addWidget(voltage, 0, 1)
    grid.addWidget(QLabel("Direnç"), 1, 0)
    grid.addWidget(resistance, 1, 1)
    # Düğme ve sonuç kendi satırlarında iki sütunu kaplar.
    grid.addWidget(calculate, 2, 0, 1, 2)
    grid.addWidget(result, 3, 0, 1, 2)
    # Giriş sütununa büyüme ağırlığı ver.
    grid.setColumnStretch(1, 1)

    def refresh():
        # value() float döndürür; akımı mA cinsine çevir.
        current = 1000 * voltage.value() / resistance.value()
        # setText hesaplanan sonucu ekrana yazar.
        result.setText(f"Akım: {current:.3f} mA")

    # clicked.connect düğmenin tıklama sinyalini hesaplama fonksiyonuna bağlar.
    calculate.clicked.connect(refresh)
    return window


if __name__ == "__main__":
    # sys.argv[1] örnek numarasıdır; verilmezse ilk örnek açılır.
    choice = sys.argv[1] if len(sys.argv) > 1 else "1"
    examples = {"1": example_1, "2": example_2, "3": example_3}
    if choice not in examples:
        # sys.exit(metin) hata mesajı ile programı sonlandırır.
        sys.exit("Kullanım: python examples.py 1|2|3")
    # QApplication Qt altyapısını kurar; örnek numarasını Qt'ye vermiyoruz.
    app = QApplication([sys.argv[0]])
    window = examples[choice]()
    # show pencereyi açar; exec_ olayları işler, sys.exit çıkış kodunu iletir.
    window.show()
    sys.exit(app.exec_())
