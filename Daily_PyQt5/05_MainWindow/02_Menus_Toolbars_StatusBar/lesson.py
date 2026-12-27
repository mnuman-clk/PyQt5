# sys: Komut satırı argümanlarını ve çıkış kodunu yönetir.
import sys
# QApplication: olay döngüsü; QMainWindow: ana pencere.
# QLabel: ölçüm göstergesi; QAction: paylaşılabilir komut.
from PyQt5.QtWidgets import QApplication, QMainWindow, QLabel, QAction


class Window(QMainWindow):
    # __init__ nesne kurulurken çalışır; self bu pencereyi temsil eder.
    def __init__(self):
        # super() ile ana sınıfın Qt altyapısını başlatırız.
        super().__init__()
        # Başlık ve başlangıç boyutu (genişlik, yükseklik).
        self.setWindowTitle("Laboratuvar ölçüm paneli")
        self.resize(440, 240)
        self.count = 0
        # Merkezi içerik olarak metin göstergesi oluştururuz.
        self.display = QLabel("Ölçüm bekleniyor")
        self.setCentralWidget(self.display)
        # QAction(metin, parent): komutun adı ve sahibi.
        self.sample_action = QAction("Örnek al", self)
        # Klavye kısayolu aynı komutu tetikler.
        self.sample_action.setShortcut("Ctrl+M")
        # Üzerine gelindiğinde durum çubuğunda açıklama gösterir.
        self.sample_action.setStatusTip("Simüle edilmiş ölçüm al")
        # triggered(bool) sinyalini parametresiz metoda bağlarız.
        self.sample_action.triggered.connect(self.sample)
        # menuBar() menü çubuğunu, addMenu() yeni menüyü döndürür.
        menu = self.menuBar().addMenu("Ölçüm")
        # Aynı QAction nesnesini menüye ekleriz.
        menu.addAction(self.sample_action)
        # addToolBar(başlık) araç çubuğunu oluşturur ve döndürür.
        toolbar = self.addToolBar("Ölçüm araçları")
        # Aynı komut araç çubuğundan da çalışır.
        toolbar.addAction(self.sample_action)
        # statusBar() durum çubuğunu döndürür; süre verilmezse mesaj kalır.
        self.statusBar().showMessage("Hazır")

    def sample(self):
        self.count += 1
        # setText(metin) mevcut etiketi günceller.
        self.display.setText(f"Örnek {self.count}: 5.00 V")
        # showMessage(metin, süre): süre milisaniye cinsindendir.
        self.statusBar().showMessage("Ölçüm tamamlandı", 2000)


if __name__ == "__main__":
    # sys.argv komut satırı seçeneklerini Qt'ye aktarır.
    app = QApplication(sys.argv)
    window = Window()
    # show() pencereyi görünür yapar.
    window.show()
    # exec_() olay döngüsünü çalıştırır; sys.exit çıkış kodunu iletir.
    sys.exit(app.exec_())
