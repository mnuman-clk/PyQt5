# sys: komut satırı argümanlarını almak ve çıkış kodunu işletim sistemine vermek için kullanılır.
import sys

# QtWidgets: pencere ve arayüz elemanlarını barındıran PyQt5 modülüdür.
# QApplication uygulamayı yönetir; QWidget temel pencereyi oluşturur.
from PyQt5.QtWidgets import QApplication, QWidget


def main():
    # sys.argv komut satırı argümanlarının listesidir; QApplication bu listeyi alarak Qt altyapısını kurar.
    app = QApplication(sys.argv)

    # QWidget() üst nesnesi verilmediğinde bağımsız bir pencere oluşturur.
    window = QWidget()

    # setWindowTitle(metin) pencerenin başlık çubuğunda görünen yazıyı belirler.
    window.setWindowTitle("PyQt5 - Ders 01")

    # resize(genislik, yukseklik) pencerenin boyutunu ayarlar.
    window.resize(500, 300)

    # show() oluşturduğumuz pencereyi görünür hale getirir.
    window.show()

    # exec_() olay döngüsünü başlatır; pencere kapanana kadar Qt olayları işler.
    # sys.exit(kod) döngüden dönen çıkış koduyla Python programını sonlandırır.
    sys.exit(app.exec_())


# Dosya doğrudan çalıştırılırsa main() çağrılır; import edilirse çağrılmaz.
if __name__ == "__main__":
    main()
