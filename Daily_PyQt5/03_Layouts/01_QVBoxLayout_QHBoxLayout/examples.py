# sys: komut satırı argümanlarını ve uygulamanın çıkış kodunu yönetir.
import sys

# QApplication olay döngüsünü, QWidget pencereyi oluşturur.
# QLabel bilgi gösterir, QPushButton kullanıcıdan komut alır.
# QVBoxLayout dikey, QHBoxLayout yatay yerleşim sağlar.
from PyQt5.QtWidgets import (
    QApplication, QWidget, QLabel, QPushButton, QVBoxLayout, QHBoxLayout
)

def example_1():
    # QWidget bağımsız pencere oluşturur.
    window = QWidget()
    # Başlık ve başlangıç boyutunu ayarlarız.
    window.setWindowTitle("Dikey ölçüm listesi")
    window.resize(320, 180)
    # QVBoxLayout etiketleri alt alta dizer.
    layout = QVBoxLayout()
    # QLabel metin gösterir; addWidget etiketi yerleşime ekler.
    for text in ("Gerilim: 5 V", "Akım: 20 mA", "Sıcaklık: 24 C"):
        layout.addWidget(QLabel(text))
    # Ana düzeni pencereye bağlarız.
    window.setLayout(layout)
    return window


def example_2():
    # QWidget pencere, QLabel durum göstergesi oluşturur.
    window = QWidget()
    status = QLabel("Kanal seçilmedi")
    # Başlık ve başlangıç boyutu.
    window.setWindowTitle("Yatay kanal seçimi")
    window.resize(400, 150)
    # Dikey ana düzen, yatay düğme satırını ve etiketi taşır.
    column = QVBoxLayout()
    row = QHBoxLayout()
    # QPushButton metinli komut düğmesi oluşturur.
    left = QPushButton("Kanal A")
    right = QPushButton("Kanal B")
    # clicked sinyalindeki checked parametresini kullanmadan etiketi güncelleriz.
    left.clicked.connect(lambda checked=False: status.setText("Kanal A"))
    right.clicked.connect(lambda checked=False: status.setText("Kanal B"))
    # addWidget(widget, stretch) yatay alanı göreli ağırlıkla dağıtır.
    row.addWidget(left, 1)
    row.addWidget(right, 2)
    # addWidget etiketi, addLayout düğme satırını ana düzene ekler.
    column.addWidget(status)
    column.addLayout(row)
    # setLayout ana düzeni pencereye bağlar.
    window.setLayout(column)
    return window


def example_3():
    # QWidget pencereyi oluşturur; başlık ve boyut başlangıç ayarlarıdır.
    window = QWidget()
    window.setWindowTitle("Esnek sensör paneli")
    window.resize(480, 260)
    # Dikey ana düzen ile iki yatay alt düzen oluştururuz.
    main = QVBoxLayout()
    readings = QHBoxLayout()
    actions = QHBoxLayout()
    # setContentsMargins dış boşluğu, setSpacing eleman aralığını belirler.
    main.setContentsMargins(18, 18, 18, 18)
    main.setSpacing(12)
    # QLabel ölçüm metnini, QPushButton komutları gösterir.
    voltage = QLabel("Gerilim: --")
    current = QLabel("Akım: --")
    sample = QPushButton("Örnek al")
    clear = QPushButton("Temizle")

    def update():
        # setText ile iki etiketi sabit simülasyon verisiyle güncelleriz.
        voltage.setText("Gerilim: 5.00 V")
        current.setText("Akım: 20 mA")

    def reset():
        # Etiketleri boş ölçüm durumuna döndürürüz.
        voltage.setText("Gerilim: --")
        current.setText("Akım: --")

    # clicked.connect tıklamaları ilgili fonksiyonlara bağlar.
    sample.clicked.connect(update)
    clear.clicked.connect(reset)
    # İki etikete eşit göreli yatay ağırlık veririz.
    readings.addWidget(voltage, 1)
    readings.addWidget(current, 1)
    # addStretch(1) esnek boşluk ekleyerek düğmeleri sağa iter.
    actions.addStretch(1)
    actions.addWidget(sample)
    actions.addWidget(clear)
    # addLayout alt düzenleri ana düzene ekler; stretch dikey boşluğu büyütür.
    main.addLayout(readings)
    main.addStretch(1)
    main.addLayout(actions)
    # Ana düzeni pencereye bağlarız.
    window.setLayout(main)
    return window


def main():
    # sys.argv ilk kullanıcı argümanından örnek numarasını alır.
    choice = sys.argv[1] if len(sys.argv) > 1 else "1"
    examples = {"1": example_1, "2": example_2, "3": example_3}
    if choice not in examples:
        # sys.exit(metin) kullanım hatasını bildirerek programı kapatır.
        sys.exit("Kullanım: python examples.py 1|2|3")
    # QApplication Qt altyapısını başlatır; örnek numarasını Qt'ye vermeyiz.
    app = QApplication([sys.argv[0]])
    window = examples[choice]()
    # show pencereyi gösterir, exec_ olay döngüsünü çalıştırır.
    window.show()
    # sys.exit olay döngüsünün çıkış kodunu iletir.
    sys.exit(app.exec_())


# Dosya doğrudan çalıştırılırsa seçilen örneği başlatır.
if __name__ == "__main__":
    main()
