# sys: örnek numarasını ve çıkış kodunu yönetir.
import sys
# QApplication olay döngüsünü, QWidget pencereyi sağlar.
from PyQt5.QtWidgets import QApplication, QWidget
# Ui_Panel, pyuic5 ile üretilen tasarım sınıfıdır.
from ui_panel import Ui_Panel


class Counter(QWidget):
    # self mevcut pencere; __init__ ilk kurulumdur.
    def __init__(self):
        # Qt pencere altyapısını başlatır.
        super().__init__()
        self.count = 0
        # Tasarım nesnesini oluşturur ve pencereye kurar.
        self.ui = Ui_Panel()
        self.ui.setupUi(self)
        # Tıklama sinyalini sayaç metoduna bağlar.
        self.ui.sampleButton.clicked.connect(self.sample)

    def sample(self):
        self.count += 1
        # Etikete güncel örnek sayısını yazar.
        self.ui.resultLabel.setText(f"Örnek sayısı: {self.count}")


class Average(QWidget):
    # self mevcut pencere; __init__ başlangıç durumunu kurar.
    def __init__(self):
        # Qt altyapısını başlatır.
        super().__init__()
        self.samples = []
        # Aynı tasarımı bağımsız bir pencereye kurar.
        self.ui = Ui_Panel()
        self.ui.setupUi(self)
        # Tıklamayı ortalama hesaplama metoduna bağlar.
        self.ui.sampleButton.clicked.connect(self.sample)

    def sample(self):
        # Sırayla üç sabit simülasyon değerinden birini seçer.
        value = (4.9, 5.0, 5.1)[len(self.samples) % 3]
        # append listeye yeni örnek ekler.
        self.samples.append(value)
        # sum toplamı, len örnek sayısını verir.
        average = sum(self.samples) / len(self.samples)
        # Etikete iki ondalıklı ortalama ve örnek sayısı yazar.
        self.ui.resultLabel.setText(
            f"Ortalama: {average:.2f} V | n={len(self.samples)}"
        )


if __name__ == "__main__":
    if len(sys.argv) != 2 or sys.argv[1] not in ("1", "2"):
        raise SystemExit("Kullanım: python examples.py 1 veya 2")
    choice = sys.argv[1]
    # Qt'ye yalnızca program adını aktarır; örnek numarası uygulamaya aittir.
    app = QApplication(sys.argv[:1])
    window = Counter() if choice == "1" else Average()
    # Pencereyi gösterir.
    window.show()
    # Olay döngüsünü başlatır ve çıkış kodunu iletir.
    sys.exit(app.exec_())
