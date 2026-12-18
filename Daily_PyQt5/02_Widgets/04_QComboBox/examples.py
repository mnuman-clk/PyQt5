# sys: örnek numarasını okumak ve çıkış kodunu iletmek için kullanılır.
import sys

# QApplication olay altyapısını, QWidget pencereyi, QComboBox listeyi,
# QLabel sonuç metnini, QPushButton kullanıcı komutunu oluşturur.
from PyQt5.QtWidgets import QApplication, QWidget, QComboBox, QLabel, QPushButton


class ExampleWindow(QWidget):
    # self mevcut nesnedir; choice hangi örneğin kurulacağını belirler.
    def __init__(self, choice):
        # Üst sınıfın pencere altyapısını hazırlar.
        super().__init__()
        # Başlığı ve başlangıç boyutunu belirler.
        self.setWindowTitle(f"QComboBox - Örnek {choice}")
        self.resize(420, 190)
        self.choice = choice
        # Açılır listeyi ve sonuç etiketini pencereye bağlar.
        self.combo = QComboBox(self)
        self.result = QLabel("", self)
        # setGeometry(x, y, genişlik, yükseklik) elemanları konumlandırır.
        self.combo.setGeometry(20, 20, 380, 30)
        self.result.setGeometry(20, 65, 380, 30)

        if choice == "1":
            # addItems(string listesi) seçenekleri sırayla ekler.
            self.combo.addItems(["Kanal 1", "Kanal 2", "Kanal 3"])
            # setCurrentIndex(1) ikinci öğeyi varsayılan seçer.
            self.combo.setCurrentIndex(1)
        elif choice == "2":
            self.fill()
            # QPushButton(metin, parent) liste yönetimi için iki komut butonu oluşturur.
            self.clear_button = QPushButton("Temizle", self)
            self.fill_button = QPushButton("Yeniden doldur", self)
            # Butonların konum ve boyutlarını belirler.
            self.clear_button.setGeometry(20, 110, 170, 30)
            self.fill_button.setGeometry(210, 110, 190, 30)
            # clicked.connect(slot) tıklamayı ilgili fonksiyona bağlar.
            # clear() listedeki tüm öğeleri kaldırır.
            self.clear_button.clicked.connect(self.combo.clear)
            self.fill_button.clicked.connect(self.fill)
        else:
            # addItem(metin, userData) görünür birimi ve sayısal dönüşüm katsayısını saklar.
            self.combo.addItem("A", 1)
            self.combo.addItem("mA", 1000)
            self.combo.addItem("µA", 1000000)

        # İndeks değiştiğinde sonuç etiketini günceller; program kaynaklı değişimler de dahildir.
        self.combo.currentIndexChanged[int].connect(self.refresh)
        # currentIndex() mevcut seçimin sırasını döndürür.
        self.refresh(self.combo.currentIndex())

    def fill(self):
        # count() öğe sayısını döndürür; dolu listeye tekrar öğe eklemeyiz.
        if self.combo.count() == 0:
            # addItems() boş listeyi başlangıç seçenekleriyle doldurur.
            self.combo.addItems(["Gerilim", "Akım", "Sıcaklık"])

    def refresh(self, index):
        if index == -1:
            # setText() seçim olmadığını kullanıcıya bildirir.
            self.result.setText("Liste boş veya seçim yok")
            return
        # currentText() seçili öğenin görünen metnini verir.
        text = self.combo.currentText()
        if self.choice == "3":
            # currentData() seçili öğenin userData katsayısını verir.
            factor = self.combo.currentData()
            # Sabit simülasyon değeri amper cinsindendir; katsayıyla birimi dönüştürürüz.
            value = 0.005 * factor
            # :g gereksiz sondaki sıfırları kaldıran sayı biçimidir.
            self.result.setText(f"Akım: {value:g} {text}")
        else:
            # Seçilen öğenin sırasını ve metnini gösterir.
            self.result.setText(f"İndeks: {index} | {text}")


def main():
    # sys.argv[1] örnek numarasıdır; argüman yoksa ilk örneği seçeriz.
    choice = sys.argv[1] if len(sys.argv) > 1 else "1"
    if choice not in ("1", "2", "3"):
        # sys.exit(metin) hata mesajıyla programı sonlandırır.
        sys.exit("Kullanım: python examples.py 1|2|3")
    # QApplication Qt altyapısını kurar; özel örnek argümanını Qt'ye vermeyiz.
    app = QApplication([sys.argv[0]])
    window = ExampleWindow(choice)
    # show() pencereyi gösterir.
    window.show()
    # exec_() olay döngüsünü başlatır; sys.exit() dönüş kodunu iletir.
    sys.exit(app.exec_())


# Dosya doğrudan çalıştırıldığında main çağrılır.
if __name__ == "__main__":
    main()
