# Ders 19 — pyuic5 ve setupUi
AI destekli özgün eğitim. Amaç: tasarım ile uygulama mantığını ayırmak. Önceki dersin panel tasarımı burada bağımsız kopya olarak bulunur.

## Çalıştırma
PyQt5 kurulu ortamda bu klasörde:
```sh
pyuic5 panel.ui -o ui_panel.py
python lesson.py
python examples.py 1
python examples.py 2
```
pyuic5 PATH üzerinde değilse python -m PyQt5.uic.pyuic panel.ui -o ui_panel.py kullan. Üretilen ui_panel.py dosyasını elle düzenleme; tasarımı değiştirince yeniden üret. Bu dosya depoya eklenmemiştir; yukarıdaki adım zorunludur.

## API
- pyuic5: XML tasarımını Python koduna çevirir; -o çıktı yoludur.
- Ui_Panel(): tasarım yardımcı nesnesi; tek başına pencere değildir.
- setupUi(window): widget ve layout nesnelerini mevcut QWidget üzerinde kurar; dönüş değeri kullanılmaz.
- Composition: self.ui = Ui_Panel(); self.ui.setupUi(self). Widget erişimi self.ui.resultLabel şeklindedir.
- loadUi çalışma anında XML okur; pyuic5 önceden Python üretir. Her ikisi de Qt 5 kullanır.

Beklenen sonuç: düğmeye basınca 5.00 V gösterilir. Örnek 1 sayacı artırır; örnek 2 sabit simülasyon örneklerinin ortalamasını hesaplar. Donanım bağlantısı yoktur.

## Kaynaklar
- https://www.riverbankcomputing.com/static/Docs/PyQt5/designer.html
- https://doc.qt.io/archives/qt-5.15/designer-quick-start.html
- https://docs.python.org/3/library/sys.html
- https://manpages.debian.org/experimental/pyqt5-dev-tools/pyuic5.1.en.html
- https://web.tecgraf.puc-rio.br/ftp_pub/lfm/CIV2802-Python-SomaDoisNumeros.pdf
- https://www.pythonguis.com/tutorials/first-steps-qt-creator/

Test: GUI ve otomatik sözdizimi testi yapılmadı. 25 dakika: 5 dk dönüşüm, 5 dk temel uygulama, 10 dk örnekler, 5 dk alıştırma.
