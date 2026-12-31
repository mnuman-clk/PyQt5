# AI destekli özgün eğitim örnekleri.
# sys: örnek numarasını ve çıkış kodunu yönetir.
import sys
# QApplication olay döngüsü; QDialog özel pencere; QDialogButtonBox düğmeler.
# QVBoxLayout dikey yerleşim; QLabel açıklama; QLineEdit metin girişi.
# QMessageBox doğrulama uyarısı.
from PyQt5.QtWidgets import (
    QApplication, QDialog, QDialogButtonBox, QVBoxLayout,
    QLabel, QLineEdit, QMessageBox
)
# SettingsDialog önceki ders dosyasındaki iki alanlı ayar penceresidir.
from lesson import SettingsDialog


def example_one():
    # Sahipsiz basit diyalog ve dikey yerleşim.
    dialog = QDialog()
    layout = QVBoxLayout(dialog)
    # Açıklama metnini yerleşime ekler.
    layout.addWidget(QLabel("Simülasyon başlatılsın mı?"))
    # İki standart düğme oluşturur.
    buttons = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
    # Sinyalleri sonuç metotlarına bağlar.
    buttons.accepted.connect(dialog.accept)
    buttons.rejected.connect(dialog.reject)
    # Düğmeleri görünür yerleşime ekler.
    layout.addWidget(buttons)
    # Modal pencere sonucunu kontrol eder.
    print("Onay" if dialog.exec_() == QDialog.Accepted else "İptal")


class ChannelDialog(QDialog):
    def __init__(self):
        # self bu nesnedir; super Qt altyapısını kurar.
        super().__init__()
        # Dikey yerleşim ve başlangıç metni.
        layout = QVBoxLayout(self)
        self.name = QLineEdit("CH1")
        # Metin alanını yerleşime ekler.
        layout.addWidget(self.name)
        # Standart düğmeleri oluşturur.
        buttons = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        # Onay önce doğrulamaya gider; iptal doğrudan kapanır.
        buttons.accepted.connect(self.validate)
        buttons.rejected.connect(self.reject)
        # Düğme kutusunu yerleşime ekler.
        layout.addWidget(buttons)

    def validate(self):
        # text() metni döndürür; strip() kenar boşluklarını temizler.
        if not self.name.text().strip():
            # Sahip, başlık ve mesaj parametreleriyle uyarı gösterir.
            QMessageBox.warning(self, "Geçersiz giriş", "Kanal adı boş olamaz.")
            return
        # Geçerli girişte Accepted sonucuyla kapatır.
        self.accept()


def example_two():
    dialog = ChannelDialog()
    # Onaylanırsa metni okur.
    if dialog.exec_() == QDialog.Accepted:
        print(dialog.name.text().strip())


def example_three():
    # İki alanlı diyalogu başlangıç değerleriyle yeniden kullanır.
    dialog = SettingsDialog(3.3, 20)
    # Onaylanan değerlerle sabit simülasyon ortalamasını hesaplar.
    if dialog.exec_() == QDialog.Accepted:
        voltage, count = dialog.values()
        print(f"Ortalama: {sum([voltage] * count) / count:.2f} V")


if __name__ == "__main__":
    # Komut satırından örnek numarası seçilir.
    choices = {"1": example_one, "2": example_two, "3": example_three}
    if len(sys.argv) != 2 or sys.argv[1] not in choices:
        sys.exit("Kullanım: python examples.py 1|2|3")
    # Qt uygulaması oluşturulur; exec_ diyalog içinde olayları işler.
    app = QApplication([sys.argv[0]])
    choices[sys.argv[1]]()
