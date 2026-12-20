# sys: komut satırı argümanlarını ve uygulamanın çıkış kodunu yönetir.
import sys

# QApplication olay döngüsünü, QWidget pencereyi oluşturur.
# QLabel bilgi gösterir, QPushButton kullanıcıdan komut alır.
# QVBoxLayout dikey, QHBoxLayout yatay yerleşim sağlar.
from PyQt5.QtWidgets import (
    QApplication, QWidget, QLabel, QPushButton, QVBoxLayout, QHBoxLayout
)

class Panel(QWidget):
    # __init__ nesne oluşturulurken çalışır; self mevcut pencereyi temsil eder.
    def __init__(self):
        # super() ile QWidget altyapısını başlatırız.
        super().__init__()
        # Başlığı ve başlangıç boyutunu belirleriz (genişlik, yükseklik).
        self.setWindowTitle("Ölçüm paneli")
        self.resize(420, 240)

        # Ana yerleşim elemanları yukarıdan aşağıya sıralar.
        column = QVBoxLayout()
        # Sol, üst, sağ, alt kenar boşluklarını belirler.
        column.setContentsMargins(16, 16, 16, 16)
        # Komşu elemanlar arasına 10 mantıksal piksel boşluk koyar.
        column.setSpacing(10)
        # QLabel(metin) sonuç bilgisini göstermek için kullanılır.
        self.status = QLabel("Ölçüm bekleniyor")
        # addWidget(widget) etiketi ana yerleşime ekler.
        column.addWidget(self.status)
        # Esnek boşluk, düğme satırını alt tarafa iter.
        column.addStretch(1)

        # İki düğmeyi yan yana yerleştirmek için yatay düzen oluştururuz.
        row = QHBoxLayout()
        # QPushButton(metin) tıklanabilir düğme oluşturur.
        measure = QPushButton("Ölç")
        reset = QPushButton("Sıfırla")
        # Düğmeleri yatay sıraya ekleriz.
        row.addWidget(measure)
        row.addWidget(reset)
        # addLayout(layout) yatay düzeni dikey düzenin içine ekler.
        column.addLayout(row)
        # setLayout(layout) ana düzeni pencereye bağlar.
        self.setLayout(column)
        # clicked.connect(fonksiyon) tıklamayı ilgili metoda bağlar.
        measure.clicked.connect(self.measure)
        reset.clicked.connect(self.reset)

    def measure(self):
        # setText(metin) etiketi örnek ölçümle günceller; donanım kullanılmaz.
        self.status.setText("Gerilim: 5.02 V (simülasyon)")

    def reset(self):
        # Etiketi başlangıç durumuna döndürür.
        self.status.setText("Ölçüm bekleniyor")


def main():
    # sys.argv komut satırı argümanlarıdır; QApplication Qt altyapısını kurar.
    app = QApplication(sys.argv)
    window = Panel()
    # show() pencereyi görünür yapar.
    window.show()
    # exec_() olayları işler; sys.exit() çıkış kodunu işletim sistemine iletir.
    sys.exit(app.exec_())


# Yalnızca doğrudan çalıştırıldığında uygulamayı başlatır.
if __name__ == "__main__":
    main()
