# Ders 18 — Qt Designer ve uic.loadUi (1 Ocak 2027)

AI destekli, özgün eğitim içeriği. Gerçek donanım kullanılmaz.

## Amaç
Görsel tasarımı Python davranışından ayırmak. .ui dosyası XML biçimindedir; Python kodu değildir.

## Designer adımları
Qt 5 Designer ayrı bir araçtır; PyQt5 çalışma zamanı tek başına Designer kurulumunu garanti etmez. Qt 5 Designer kuruluysa panel.ui dosyasını File > Open ile aç. Sıfırdan oluşturmak için Widget şablonunu seç, QLabel ve QPushButton ekle, objectName alanlarını resultLabel ve sampleButton yap, dikey layout uygula, panel.ui olarak kaydet. Ctrl+R ile önizle. Hazır XML dosyası da dersle birlikte verilmiştir; Designer olmadan çalıştırılabilir.

## API
- uic.loadUi(uifile, baseinstance=None): XML yolunu alır; baseinstance verilirse mevcut uyumlu pencereyi doldurur, yoksa yeni pencere döndürür.
- objectName: Python'da erişilen widget adıdır; text görünen yazıdır.
- Path(__file__).resolve().parent: betiğin mutlak klasörünü verir; çalışma dizininden bağımsız yükleme sağlar.
- clicked.connect(slot): tıklamayı fonksiyona bağlar.
- setText(text): etiketin metnini değiştirir.

## Çalıştırma
PyQt5 bağımlılığını ana requirements.txt üzerinden kur.
```bash
python lesson.py
python examples.py 1
python examples.py 2
```
Temel ders: tıklayınca 5.00 V. Örnek 1: sınıf yazmadan 3.30 V. Örnek 2: ilk üç tıklamada 4.90, 4.95, 5.00 V ortalama. Dosya adı ve objectName değerleri korunmalıdır.

## Kaynaklar
- Riverbank PyQt5 (resmi bağlantı, bu çalışmada doğrudan erişilemedi): https://www.riverbankcomputing.com/static/Docs/PyQt5/designer.html
- PyQt5 5.9 referans arşivi: https://docs.huihoo.com/pyqt/PyQt5/designer.html
- Qt 5.15 Designer (resmi bağlantı, doğrudan erişilemedi): https://doc.qt.io/archives/qt-5.15/designer-quick-start.html
- Python pathlib: https://docs.python.org/3/library/pathlib.html
- PUC-Rio mühendislik dersi, Qt 5 Designer: https://web.tecgraf.puc-rio.br/ftp_pub/lfm/CIV2802-MyGLDrawerTutorial-Python.pdf
- PyQt5 uygulamalı kaynak: https://www.pythonguis.com/faq/importing-the-ui-form/

## Test ve süre
25 dakika: 5 dk tasarım, 5 dk temel kod, 10 dk örnekler, 5 dk alıştırma. Otomatik sözdizimi ve GUI çalıştırma testi yapılmadı.
