# AI destekli eğitim örnekleri.
# sys: Örnek numarasını ve uygulamanın çıkış kodunu yönetir.
import sys
# QApplication olay döngüsü, QWidget pencere, QVBoxLayout dikey yerleşim sağlar.
# QLabel metin gösterir, QLineEdit metin alır, QPushButton tıklama alır.
# QSpinBox tam sayı alır, QCheckBox bağımsız seçim sağlar.
from PyQt5.QtWidgets import (QApplication, QWidget, QVBoxLayout, QLabel,
                             QLineEdit, QPushButton, QSpinBox, QCheckBox)


def example1(layout):
    # Metin girişi, sonuç etiketi ve temizleme düğmesi oluşturur.
    entry = QLineEdit()
    label = QLabel("Kanal: ")
    clear = QPushButton("Temizle")
    # addWidget(widget) elemanları dikey sıraya ekler.
    for widget in (entry, label, clear):
        layout.addWidget(widget)
    # textChanged(str) yeni metni lambda fonksiyonuna iletir.
    # setText(str) etiketi günceller; ikinci bağlantı konsola yazar.
    entry.textChanged.connect(lambda text: label.setText("Kanal: " + text))
    entry.textChanged.connect(print)
    # clear() giriş alanını boşaltır; tıklama parametresi kullanılmaz.
    clear.clicked.connect(entry.clear)


def example2(layout):
    # İki tam sayı girişi ve bir sonuç etiketi oluşturur.
    voltage = QSpinBox()
    resistance = QSpinBox()
    result = QLabel()
    # setRange(min, max) geçerli aralığı belirler; direnç sıfır olamaz.
    voltage.setRange(0, 24)
    resistance.setRange(100, 10000)
    # setValue(int) başlangıç değerini atar.
    voltage.setValue(5)
    resistance.setValue(1000)
    # setSuffix(str) gösterilen sayıya birim ekler.
    voltage.setSuffix(" V")
    resistance.setSuffix(" Ω")
    # addWidget(widget) girişleri ve sonucu pencereye yerleştirir.
    for widget in (voltage, resistance, result):
        layout.addWidget(widget)

    def refresh():
        # value() mevcut tam sayıyı döndürür; sonuç mA cinsindendir.
        current = 1000 * voltage.value() / resistance.value()
        # setText(str) hesaplanan sonucu gösterir.
        result.setText(f"Akım: {current:.3f} mA")

    # valueChanged[int] sayısal sinyal imzasını seçer.
    # İki farklı sinyal aynı slotu çalıştırır; slot ek argümanı kullanmaz.
    voltage.valueChanged[int].connect(refresh)
    resistance.valueChanged[int].connect(refresh)
    refresh()


def example3(layout):
    # Simüle edilen örnek sayacı ve kayıt tercihi oluşturur.
    sample = QPushButton("Örnek al")
    enabled = QCheckBox("Kayıt bağlantısı")
    display = QLabel("Örnek: 0")
    log = QLabel("Kayıt: yok")
    count = 0
    # addWidget(widget) elemanları yerleşime ekler.
    for widget in (sample, enabled, display, log):
        layout.addWidget(widget)

    def increment():
        nonlocal count
        count += 1
        # setText(str) sayaç etiketini günceller.
        display.setText(f"Örnek: {count}")

    def record():
        # setText(str) son kaydı gösterir; gerçek donanım veya dosya yoktur.
        log.setText(f"Kayıt: {count}")

    def toggle(checked):
        # toggled(bool) seçim durumunu iletir.
        if checked:
            # connect(slot) yalnızca kayıt işlevini ekler.
            sample.clicked.connect(record)
        else:
            # disconnect(slot) yalnızca belirtilen bağlantıyı kaldırır.
            sample.clicked.disconnect(record)

    # Sayaç bağlantısı kalıcıdır; kayıt bağlantısı başlangıçta kapalıdır.
    sample.clicked.connect(increment)
    # Checkbox her durum değişiminde bağlantıyı bir kez değiştirir.
    enabled.toggled.connect(toggle)


if __name__ == "__main__":
    # sys.argv[1] çalıştırılacak örnek numarasıdır.
    choices = {"1": example1, "2": example2, "3": example3}
    if len(sys.argv) != 2 or sys.argv[1] not in choices:
        raise SystemExit("Kullanım: python examples.py 1|2|3")
    selected = choices[sys.argv[1]]
    # Qt'ye yalnızca program adını iletir; örnek numarası bize aittir.
    app = QApplication(sys.argv[:1])
    # QWidget ana pencereyi, QVBoxLayout(parent) bağlı yerleşimi oluşturur.
    window = QWidget()
    layout = QVBoxLayout(window)
    # setWindowTitle(str) pencere başlığını belirler.
    window.setWindowTitle("Sinyal ve slot örneği")
    selected(layout)
    # show() pencereyi açar; exec_() olay döngüsünü başlatır.
    window.show()
    sys.exit(app.exec_())
