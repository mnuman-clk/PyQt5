# Ders 14 — QMessageBox (28 Aralık 2026)

AI destekli, özgün eğitim içeriği. Amaç: bilgi, uyarı, hata ve onay pencereleriyle kullanıcı kararlarını yönetmek. Tüm ölçümler simülasyondur.

## API
- information(parent, title, text), warning(...) ve critical(...): ilgili simgeyle modal mesaj gösterir; standart düğme kodunu döndürür.
- question(parent, title, text, buttons, defaultButton): kullanıcının seçimini döndürür. parent sahip pencere, title başlık, text mesaj, buttons düğme maskesi, defaultButton Enter ile seçilen düğmedir.
- QMessageBox(parent), setIcon(icon), setWindowTitle(title), setText(text), setInformativeText(text), setDetailedText(text): özelleştirilmiş kutu oluşturur.
- setStandardButtons(buttons), setDefaultButton(button): düğmeleri ve varsayılanı belirler.
- exec_(): modal kutuyu çalıştırır ve seçilen standart düğme kodunu döndürür. Çağıran metot bekler; Qt olayları işlemeye devam eder.
- Yes | Cancel iki düğmeyi birleştirir. Sadece Yes ile işlem yap; Cancel varsayılan olsun.

## Çalıştırma
Serinin kökünde python -m pip install -r requirements.txt; ardından bu klasörde:
```bash
python lesson.py
python examples.py 1
python examples.py 2
```
Beklenen: örnek al sayacı artırır ve 5 V bilgisi gösterir. Sıfırlama yalnızca Yes ile gerçekleşir. Örnek 1'de 5.5 V üstünde uyarı, diğer durumda bilgi; örnek 2'de ayrıntılı simülasyon hatası görülür. 5.5 V yalnızca eğitim eşiğidir. GUI ve otomatik sözdizimi testi yapılmadı.

## Kaynaklar
- Riverbank: https://www.riverbankcomputing.com/static/Docs/PyQt5/
- Qt 5.15 referans aynası: https://www.qthub.com/static/doc/qt5/qtwidgets/qmessagebox.html
- Python: https://docs.python.org/3/library/sys.html
- Konstanz Üniversitesi, Computerphysik II, s. 28: https://theorie.physik.uni-konstanz.de/CPII-WS2223/VL/Python-Intro.pdf#page=28

## 25 dakika
5 dk API, 5 dk temel ders, 10 dk örnekler, 5 dk alıştırma.
