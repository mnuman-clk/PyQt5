# AI destekli çözümlü örnekler.
# sys: Örnek numarasını komut satırından okumak için.
import sys

# QApplication Qt uygulamasını, QInputDialog veri girişini sağlar.
# QLineEdit.Normal metni gizlemeden gösterir; QMessageBox sonucu bildirir.
from PyQt5.QtWidgets import QApplication, QInputDialog, QLineEdit, QMessageBox


def example_one():
    # Sahip yok, başlık, soru, görünür metin modu ve başlangıç metni.
    # getText (str, bool) döndürür.
    name, ok = QInputDialog.getText(
        None, "Kanal", "Kanal adı:", QLineEdit.Normal, "CH1"
    )
    # strip baştaki ve sondaki boşlukları temizler.
    if ok and name.strip():
        # Sahip, başlık ve sonuç metniyle bilgi kutusu açar.
        QMessageBox.information(None, "Kanal", name.strip())


def example_two():
    # getInt: sahip, başlık, soru, başlangıç, min, max, artış adımı.
    # Sonuç (int, bool); iptal edilirse hesaplamayı durdur.
    count, ok = QInputDialog.getInt(
        None, "Örnekleme", "Örnek sayısı:", 10, 1, 100, 1
    )
    if not ok:
        return
    # getItem: seçenek listesi, başlangıç indeksi ve düzenlenebilirlik.
    # False yalnızca listedeki değerlerin seçilmesine izin verir.
    mode, ok = QInputDialog.getItem(
        None, "Kanal", "Ölçüm türü:", ["Gerilim", "Akım"], 0, False
    )
    if not ok:
        return
    # getDouble: başlangıç, alt/üst sınır ve ondalık basamak sayısı.
    value, ok = QInputDialog.getDouble(
        None, "Simülasyon", "Sabit örnek değeri:", 1.0, 0.0, 24.0, 2
    )
    if ok:
        unit = "V" if mode == "Gerilim" else "A"
        # Bilgi kutusunda simüle edilen sabit örneklerin ortalamasını gösterir.
        QMessageBox.information(
            None, "Sonuç", f"{count} örnek; ortalama: {value:.2f} {unit}"
        )


if __name__ == "__main__":
    # Örnek numarası 1 veya 2 olmalıdır.
    if len(sys.argv) != 2 or sys.argv[1] not in ("1", "2"):
        raise SystemExit("Kullanım: python examples.py 1 veya 2")
    choice = sys.argv[1]
    # Qt'ye yalnızca program adını iletir; örnek numarası uygulamaya aittir.
    app = QApplication([sys.argv[0]])
    # Statik modal diyaloglar kendi yerel olay döngülerini çalıştırır.
    # Kalıcı ana pencere olmadığından ayrıca app.exec_() çağırmıyoruz.
    if choice == "1":
        example_one()
    else:
        example_two()
