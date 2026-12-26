# sys: örnek seçimi, Qt argümanları ve çıkış kodu için kullanılır.
import sys
# QApplication olay döngüsü, QMainWindow ana pencere, QWidget içerik kabıdır.
# QLabel metin gösterir, QFormLayout etiket ve girişleri eşler.
# QDoubleSpinBox ondalıklı giriş, QPushButton tıklama sağlar.
from PyQt5.QtWidgets import (QApplication, QMainWindow, QWidget, QLabel,
                             QFormLayout, QDoubleSpinBox, QPushButton)


def example_one():
    # Ana pencereyi ve başlığını oluşturur.
    window = QMainWindow()
    window.setWindowTitle("Referans gerilimi")
    # Tek bir QLabel de doğrudan merkezi widget olabilir.
    window.setCentralWidget(QLabel("Referans: 3.30 V"))
    # centralWidget() mevcut merkezi widget nesnesini döndürür.
    print(type(window.centralWidget()).__name__)
    return window


def example_two():
    # Ana pencere ve merkezi form kabını oluşturur.
    window = QMainWindow()
    window.setWindowTitle("Güç hesaplayıcı")
    panel = QWidget()
    # Form yerleşimini panel üzerine kurar.
    form = QFormLayout(panel)
    # Ondalıklı girişleri oluşturur; aralık alt ve üst sınırdır.
    voltage = QDoubleSpinBox()
    voltage.setRange(0, 24)
    voltage.setValue(5)
    current = QDoubleSpinBox()
    current.setRange(0, 5)
    current.setValue(0.2)
    # Başlangıç metni ve düğme etiketi.
    result = QLabel("Bekleniyor")
    button = QPushButton("Hesapla")
    # addRow(etiket, widget) iki sütunlu satır ekler.
    form.addRow("Gerilim (V)", voltage)
    form.addRow("Akım (A)", current)
    # Tek widget verilen satır iki sütunu kaplar.
    form.addRow(button)
    form.addRow("Güç", result)

    def calculate():
        # value() girişlerin güncel sayısal değerini döndürür.
        # setText() hesaplanan gücü metin olarak gösterir.
        result.setText(f"{voltage.value() * current.value():.2f} W")

    # Tıklama gerçekleştiğinde hesaplama fonksiyonunu çağırır.
    button.clicked.connect(calculate)
    # Form kabını ana pencerenin merkezi yapar.
    window.setCentralWidget(panel)
    return window


if __name__ == "__main__":
    # İlk komut satırı argümanı örnek numarasıdır.
    choice = sys.argv[1] if len(sys.argv) > 1 else "1"
    if choice not in ("1", "2"):
        sys.exit("Örnek numarası 1 veya 2 olmalı.")
    # Qt'ye yalnızca program adını geçirir; örnek numarası uygulamaya özeldir.
    app = QApplication(sys.argv[:1])
    window = example_one() if choice == "1" else example_two()
    # Pencereyi gösterir ve olay döngüsünü başlatır.
    window.show()
    sys.exit(app.exec_())
