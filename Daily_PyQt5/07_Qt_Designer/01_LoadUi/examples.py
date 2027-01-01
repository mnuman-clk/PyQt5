# sys: örnek numarasını ve çıkış kodunu yönetir.
import sys
# uic: .ui dosyasından yeni pencere oluşturur.
from PyQt5 import uic
# QApplication Qt olay döngüsünü başlatır.
from PyQt5.QtWidgets import QApplication
# UI_PATH tasarım yoludur; Panel önceki dersin QWidget alt sınıfıdır.
from lesson import UI_PATH, Panel


def example_one():
    # İkinci parametre verilmezse loadUi yeni QWidget döndürür.
    window = uic.loadUi(str(UI_PATH))
    # clicked sinyali, etiketi güncelleyen çağrılabilir fonksiyona bağlanır.
    window.sampleButton.clicked.connect(
        lambda: window.resultLabel.setText("3.30 V")
    )
    return window


class AveragePanel(Panel):
    # self mevcut paneldir; __init__ başlangıç durumunu hazırlar.
    def __init__(self):
        # Üst sınıf tasarımı yükler ve sample metodunu bağlar.
        super().__init__()
        self.samples = []
        # Düğmenin görünen metnini değiştirir; objectName aynı kalır.
        self.sampleButton.setText("Ortalamaya örnek ekle")

    def sample(self):
        # Donanım yerine sabit bir eğitim dizisinden sırayla değer seçilir.
        values = (4.9, 5.0, 5.1)
        self.samples.append(values[len(self.samples) % len(values)])
        average = sum(self.samples) / len(self.samples)
        # Etikette örnek sayısını ve aritmetik ortalamayı gösterir.
        self.resultLabel.setText(f"N={len(self.samples)} | {average:.2f} V")


if __name__ == "__main__":
    if len(sys.argv) != 2 or sys.argv[1] not in ("1", "2"):
        raise SystemExit("Kullanım: python examples.py 1 veya 2")
    choice = sys.argv[1]
    # Örnek numarası Qt argümanı değildir; yalnızca betik adını geçiririz.
    app = QApplication(sys.argv[:1])
    window = example_one() if choice == "1" else AveragePanel()
    # Seçilen pencereyi görünür yapar.
    window.show()
    # Olay döngüsü kapanana kadar çalışır ve çıkış kodunu döndürür.
    sys.exit(app.exec_())
