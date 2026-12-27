# sys: örnek seçimi ve çıkış kodu için.
import sys
# QApplication: olay döngüsü; QMainWindow: ana pencere.
# QLabel: sonuç göstergesi; QAction: menü ve araç komutu.
from PyQt5.QtWidgets import QApplication, QMainWindow, QLabel, QAction


def example_one():
    # Ana pencere ve merkezi etiket oluşturulur.
    window = QMainWindow()
    label = QLabel("3.30 V")
    window.setCentralWidget(label)
    # QAction(metin, parent) pencereye ait komut oluşturur.
    reset = QAction("Temizle", window)
    # triggered sinyali etiketi temizleyen fonksiyonu çağırır.
    reset.triggered.connect(lambda: label.setText("Ölçüm yok"))
    # Menü çubuğuna yeni menü ve komut eklenir.
    window.menuBar().addMenu("İşlem").addAction(reset)
    return window


class Monitor(QMainWindow):
    # __init__ kurulum metodudur; self mevcut nesnedir.
    def __init__(self):
        # Ana sınıfın pencere altyapısını başlatır.
        super().__init__()
        # Merkezi göstergeyi kurar.
        self.label = QLabel("İzleme kapalı")
        self.setCentralWidget(self.label)
        # Pencereye ait, iki durumlu komut oluşturur.
        self.monitor = QAction("İzleme", self)
        # True, komutun seçili/seçili değil durumunu tutmasını sağlar.
        self.monitor.setCheckable(True)
        # toggled(bool) yeni seçim durumunu alıcıya iletir.
        self.monitor.toggled.connect(self.update_state)
        # Aynı nesne iki farklı arayüzde paylaşılır.
        self.menuBar().addMenu("Görünüm").addAction(self.monitor)
        self.addToolBar("Kontrol").addAction(self.monitor)
        # Başlangıç durumunu alt çubukta gösterir.
        self.statusBar().showMessage("Hazır")

    def update_state(self, enabled):
        # enabled sinyalden gelen bool değerdir; donanım kontrolü yoktur.
        state = "İzleme açık" if enabled else "İzleme kapalı"
        # Etiketi ve durum çubuğunu aynı metinle günceller.
        self.label.setText(state)
        self.statusBar().showMessage(state)


if __name__ == "__main__":
    # Örnek numarası Qt başlatılmadan önce okunur.
    choice = sys.argv[1] if len(sys.argv) > 1 else "1"
    if choice not in ("1", "2"):
        sys.exit("Örnek numarası 1 veya 2 olmalı.")
    # sys.argv komut satırı argümanlarıdır; örnek numarasını Qt'ye vermiyoruz.
    app = QApplication(sys.argv[:1])
    window = example_one() if choice == "1" else Monitor()
    # Pencereyi görünür yapar.
    window.show()
    # Olay döngüsünü başlatır ve çıkış kodunu işletim sistemine iletir.
    sys.exit(app.exec_())
