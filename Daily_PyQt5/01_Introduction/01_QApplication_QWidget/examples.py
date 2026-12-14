# sys: örnek numarasını komut satırından okumak ve çıkış kodunu iletmek için kullanılır.
import sys

# QApplication uygulamanın olay yönetimini, QWidget ise pencere oluşturmayı sağlar.
from PyQt5.QtWidgets import QApplication, QWidget


def example_1():
    # QWidget() boş bir bağımsız pencere oluşturur.
    window = QWidget()
    # setWindowTitle(metin) pencereye başlık verir.
    window.setWindowTitle("Sabit boyutlu pencere")
    # setFixedSize(genislik, yukseklik) pencerenin yeniden boyutlandırılmasını engeller.
    window.setFixedSize(400, 250)
    # return pencereyi main fonksiyonuna gönderir; böylece nesne yaşamaya devam eder.
    return window


def example_2():
    # QWidget() yeni bir pencere nesnesi oluşturur.
    window = QWidget()
    # setWindowTitle(metin) başlık çubuğundaki yazıyı ayarlar.
    window.setWindowTitle("Konumlandırılmış pencere")
    # setGeometry(x, y, genislik, yukseklik) konum ve boyutu tek çağrıda belirler.
    window.setGeometry(100, 100, 600, 400)
    return window


# QWidget'ten türeyen bu sınıf, pencerenin ayarlarını tek yerde toplamamızı sağlar.
class MeasurementPanel(QWidget):
    # __init__ nesne oluşturulurken çalışır; self oluşturulan nesneyi temsil eder.
    def __init__(self):
        # super().__init__() üst sınıfın pencere altyapısını hazırlar.
        super().__init__()
        # setWindowTitle(metin) ölçüm panelinin başlığını belirler.
        self.setWindowTitle("Ölçüm Paneli")
        # resize(genislik, yukseklik) pencerenin başlangıç boyutunu ayarlar.
        self.resize(700, 450)


def main():
    # sys.argv[1] ilk kullanıcı argümanıdır; argüman verilmezse örnek 1 seçilir.
    choice = sys.argv[1] if len(sys.argv) > 1 else "1"
    # Sözlük, örnek numaralarını çağrılabilir fonksiyon ve sınıflarla eşleştirir.
    examples = {"1": example_1, "2": example_2, "3": MeasurementPanel}
    # Geçersiz seçimde pencere açmadan kullanım bilgisini veririz.
    if choice not in examples:
        # sys.exit(metin) hata mesajı gösterip programı hata koduyla kapatır.
        sys.exit("Kullanım: python examples.py 1|2|3")

    # QApplication(argümanlar) Qt altyapısını kurar; örnek numarasını Qt'ye vermiyoruz.
    app = QApplication([sys.argv[0]])
    # Seçilen fonksiyonu veya sınıfı çağırarak pencereyi elde ederiz.
    window = examples[choice]()
    # show() pencereyi ekranda gösterir.
    window.show()
    # exec_() olayları işler; sys.exit(kod) uygulamanın çıkış kodunu iletir.
    sys.exit(app.exec_())


# Yalnızca dosya doğrudan çalıştırıldığında örnek başlatılır.
if __name__ == "__main__":
    main()
