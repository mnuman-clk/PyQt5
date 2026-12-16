# sys: komut satırı argümanlarını ve uygulamanın çıkış kodunu yönetir.
import sys

# QtWidgets: QApplication olay yönetimi, QWidget pencere, QLabel çıktı,
# QLineEdit metin girişi ve QPushButton kullanıcı komutu için kullanılır.
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QLineEdit, QPushButton


class DevicePanel(QWidget):
    # __init__ nesne kurulurken çalışır; self mevcut pencereyi temsil eder.
    def __init__(self):
        # super().__init__() QWidget altyapısını hazırlar.
        super().__init__()
        # setWindowTitle(metin) başlığı, setFixedSize(genişlik, yükseklik) sabit boyutu ayarlar.
        self.setWindowTitle("Cihaz adı")
        self.setFixedSize(460, 200)

        # QLineEdit(parent) boş giriş alanı oluşturur; self sahip penceredir.
        self.entry = QLineEdit(self)
        # setGeometry(x, y, genişlik, yükseklik) alanı pencereye yerleştirir.
        self.entry.setGeometry(20, 20, 420, 30)
        # setPlaceholderText(metin) yalnızca boş alanda ipucu gösterir.
        self.entry.setPlaceholderText("Cihaz adını gir")
        # setMaxLength(n) en fazla n karakter girilmesini sağlar.
        self.entry.setMaxLength(40)

        # QLabel(metin, parent) sonucu gösterecek etiketi oluşturur.
        self.result = QLabel("Bekleniyor", self)
        self.result.setGeometry(20, 110, 420, 40)

        # QPushButton(metin, parent) tıklanabilir komut elemanı oluşturur.
        show_button = QPushButton("Göster", self)
        show_button.setGeometry(20, 65, 120, 30)
        # clicked.connect(fonksiyon) tıklamayı fonksiyona bağlar; parantez eklemeyiz.
        show_button.clicked.connect(self.show_name)

        clear_button = QPushButton("Temizle", self)
        clear_button.setGeometry(155, 65, 120, 30)
        # clear() girişteki gerçek metni siler; tıklama anında çağrılır.
        clear_button.clicked.connect(self.entry.clear)

        default_button = QPushButton("Varsayılan", self)
        default_button.setGeometry(290, 65, 150, 30)
        default_button.clicked.connect(self.load_default)
        # returnPressed sinyali Enter basıldığında aynı gösterme fonksiyonunu çağırır.
        self.entry.returnPressed.connect(self.show_name)

    def show_name(self):
        # text() mevcut girişi str olarak döndürür; strip() kenar boşluklarını siler.
        name = self.entry.text().strip()
        # setText(metin) QLabel üzerindeki çıktıyı değiştirir.
        self.result.setText("Cihaz: " + name if name else "Bir cihaz adı gir.")

    def load_default(self):
        # setText(metin) QLineEdit içine gerçek bir başlangıç değeri yazar.
        self.entry.setText("Sensör-01")


def main():
    # sys.argv komut satırı listesidir; QApplication Qt altyapısını bir kez kurar.
    app = QApplication(sys.argv)
    window = DevicePanel()
    # show() pencereyi görünür yapar.
    window.show()
    # exec_() olay döngüsünü çalıştırır; sys.exit(kod) çıkış kodunu iletir.
    sys.exit(app.exec_())


# Dosya doğrudan çalıştırılırsa main başlatılır.
if __name__ == "__main__":
    main()
